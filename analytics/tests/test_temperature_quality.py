from datetime import date
from types import SimpleNamespace

import pytest

from earthship_energy import daily, temperature_quality
from earthship_energy.config import load_source_config
from earthship_energy.series import local_day_bounds
from weather_temperature_evidence import TemperaturePolicy
import weather_temperature_config
import weather_temperature_history
import hourly_temperature_runtime


def test_north_wall_quality_uses_closed_receipt_window_not_numeric_rows(monkeypatch):
    start, end = local_day_bounds(date(2026, 9, 23), "America/Denver")
    policy = TemperaturePolicy("AmbientWeather-WH31E", 193, -80, 160, 120)
    monkeypatch.setattr(weather_temperature_config, "load_temperature_receiver_configuration",
                        lambda _path: ({"north_wall": policy}, None))
    monkeypatch.setattr(hourly_temperature_runtime, "read_db_config", lambda _path: {})
    calls = []

    def read(factory, **kwargs):
        calls.append(kwargs)
        assert kwargs["stream"] == "north_wall"
        assert kwargs["include_provenance"] is True
        return dict(covered_seconds=85954.173886, total_seconds=86400,
                    maximum_gap_seconds=373.823224, gap_count=3,
                    history_sha256="a" * 64)

    monkeypatch.setattr(weather_temperature_history, "fetch_temperature_window", read)
    result = temperature_quality.read_north_wall_quality(
        "/unused/database", "/unused/policy", start=start, end=end,
        assessed_at=end, row_count=1, first_at=start, last_at=start,
    )
    assert len(calls) == 1
    assert result["quality"] == "ok"
    assert result["coverage"] == pytest.approx(85954.173886 / 86400)
    assert result["stale_intervals"] == 3
    assert result["row_count"] == 1  # A held numeric row cannot create coverage.
    assert result["detail"]["maximum_gap_seconds"] == 373.823224
    assert result["detail"]["history_sha256"] == "a" * 64


def test_north_wall_wrong_identity_or_unavailable_history_fails_closed(monkeypatch):
    start, end = local_day_bounds(date(2026, 9, 23), "America/Denver")
    monkeypatch.setattr(weather_temperature_config, "load_temperature_receiver_configuration",
                        lambda _path: ({"north_wall": TemperaturePolicy(
                            "AmbientWeather-WH31E", 194, -80, 160, 120)}, None))
    monkeypatch.setattr(hourly_temperature_runtime, "read_db_config", lambda _path: {})
    arguments = dict(db_config_path="/unused/database", policy_path="/unused",
                     start=start, end=end, assessed_at=end, row_count=0,
                     first_at=None, last_at=None)
    with pytest.raises(ValueError, match="identity mismatch"):
        temperature_quality.read_north_wall_quality(**arguments)
    monkeypatch.setattr(weather_temperature_config, "load_temperature_receiver_configuration",
                        lambda _path: ({"north_wall": TemperaturePolicy(
                            "AmbientWeather-WH31E", 193, -80, 160, 120)}, None))
    monkeypatch.setattr(weather_temperature_history, "fetch_temperature_window",
                        lambda *_args, **_kwargs: (_ for _ in ()).throw(
                            RuntimeError("history unavailable")))
    with pytest.raises(RuntimeError, match="history unavailable"):
        temperature_quality.read_north_wall_quality(**arguments)


def test_daily_north_wall_opt_in_requires_complete_elapsed_evidence(monkeypatch):
    config = load_source_config()
    tables = {name: f"item{i:04d}" for i, name in enumerate(sorted(daily.REQUIRED_DAILY), 1)}
    tables[temperature_quality.NORTH_WALL_SOURCE] = "item0099"
    resolved = [SimpleNamespace(canonical_name=name, table_name=table)
                for name, table in tables.items()]
    day = date(2026, 9, 23)
    start, end = local_day_bounds(day, config.timezone)
    db_config = object()
    options = dict(temperature_evidence_db_config=db_config,
                   temperature_evidence_policy="/unused/policy",
                   temperature_evidence_assessed_at=end)
    with pytest.raises(ValueError, match="complete temperature evidence"):
        daily.build_daily_snapshot(object(), config, resolved, day,
                                   temperature_evidence_db_config=db_config)
    with pytest.raises(ValueError, match="elapsed local day"):
        daily.build_daily_snapshot(object(), config, resolved, day,
                                   **{**options, "temperature_evidence_assessed_at": start})

    calls = []
    monkeypatch.setattr(daily, "read_north_wall_quality", lambda *args, **kwargs: (
        calls.append((args, kwargs)) or dict(canonical_name=temperature_quality.NORTH_WALL_SOURCE,
        coverage=0.9, quality="ok", stale_intervals=1)))
    monkeypatch.setattr(daily, "fetch_numeric_series", lambda *_args: [])
    monkeypatch.setattr(daily, "fetch_text_series", lambda *_args: [])
    monkeypatch.setattr(daily, "fetch_observation_stats", lambda *_args: (0, None, None))
    monkeypatch.setattr(daily, "fetch_snow_state_as_of", lambda *_args: None)
    # The legacy SoC branch lets this test isolate the optional temperature path.
    from dataclasses import replace
    config = replace(config, sources=tuple(
        replace(source, stale_policy="status_must_equal_OK", freshness_item="BMS_Comms_Status")
        if source.canonical_name == "battery.soc_pct" else source for source in config.sources))
    result = daily.build_daily_snapshot(object(), config, resolved, day, **options)
    assert len(calls) == 1
    assert calls[0][1]["row_count"] == 0
    assert next(row for row in result["source_quality"]
                if row["canonical_name"] == temperature_quality.NORTH_WALL_SOURCE)["coverage"] == 0.9


def test_v2_policy_selects_only_its_declared_north_wall_epoch(monkeypatch):
    start, end = local_day_bounds(date(2026, 11, 1), "America/Denver")
    policy = TemperaturePolicy("AmbientWeather-WH31E", 193, -80, 160, 120)
    epoch = "fa410996-5291-4ee9-bd95-69d59101cb51"
    epochs = {"north_wall": epoch}
    monkeypatch.setattr(weather_temperature_config, "load_temperature_receiver_configuration",
                        lambda path: ({"north_wall": policy}, epochs))
    monkeypatch.setattr(hourly_temperature_runtime, "read_db_config", lambda path: {})
    monkeypatch.setattr(weather_temperature_history, "fetch_temperature_window",
                        lambda *a, **kw: pytest.fail("version fallback"))
    calls = []

    def read(factory, **kwargs):
        calls.append(kwargs)
        assert kwargs["sensor_epoch"] == epoch
        assert kwargs["policy"] is policy
        assert kwargs["include_provenance"]
        return dict(covered_seconds=0, total_seconds=90000, gap_count=1,
                    maximum_gap_seconds=90000, history_sha256="a" * 64)

    monkeypatch.setattr(weather_temperature_history, "fetch_temperature_window_v2", read)
    arguments = dict(db_config_path="/unused", policy_path="/unused", start=start,
                     end=end, assessed_at=end, row_count=100, first_at=start, last_at=start)
    result = temperature_quality.read_north_wall_quality(**arguments)
    assert result["coverage"] == 0
    assert result["quality"] == "insufficient_data"
    assert result["detail"]["policy"] == "atomic_temperature_evidence_v2"
    assert result["detail"]["sensor_epoch"] == epoch
    epochs.clear()
    with pytest.raises(ValueError, match="epoch"):
        temperature_quality.read_north_wall_quality(**arguments)
    assert len(calls) == 1


def test_receipts_match_configured_version_and_epoch_without_extending_validity(tmp_path, monkeypatch):
    import json
    from weather_temperature_evidence import temperature_receipt

    start, end = local_day_bounds(date(2026, 3, 8), 'America/Denver')
    epoch = 'fa410996-5291-4ee9-bd95-69d59101cb51'
    receiver = '7b3474e8-de03-4ff7-9557-4f47fba5e226'
    config = tmp_path / 'policy.json'
    fields = dict(model='AmbientWeather-WH31E', sensor_id=193, minimum_f=-80,
                  maximum_f=160, validity_seconds=120)
    record = temperature_receipt(dict(model=fields['model'], id='193', tempinf='70'),
                                 policy=TemperaturePolicy(**fields),
                                 stream_epoch=receiver, received_at=start)
    rows = []
    monkeypatch.setattr(hourly_temperature_runtime, 'read_db_config', lambda path: {})
    monkeypatch.setattr(weather_temperature_history, '_fetch_rows', lambda *_: rows)
    for version, receipt, phase, expected in [
            (1, 1, None, 120), (2, 1, None, 0), (1, 2, epoch, 0),
            (2, 2, receiver, 0), (2, 2, epoch, 120)]:
        policy = dict(fields, sensor_epoch=epoch) if version == 2 else fields
        config.write_text(json.dumps(dict(version=version, streams={'north_wall': policy})))
        reading = dict(record, version=2, sensorEpoch=phase) if receipt == 2 else record
        rows[:] = [(start, json.dumps(dict(version=receipt, streamEpoch=receiver,
                                           records={'north_wall': reading})))]
        result = temperature_quality.read_north_wall_quality(
            '/unused', config, start=start, end=end, assessed_at=end,
            row_count=90, first_at=start, last_at=start)
        assert result['detail']['valid_seconds'] == expected
        assert result['coverage'] == pytest.approx(expected / 82800)
        assert result['quality'] == 'insufficient_data'
