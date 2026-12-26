from dataclasses import replace
from datetime import date
from types import SimpleNamespace

import pytest

from earthship_energy import daily
from earthship_energy.config import ROOM_SAMPLE_ITEMS, load_source_config


@pytest.mark.parametrize('role', ['original', 'required', 'replaced'])
@pytest.mark.parametrize('day,retained', [
    (date(2026, 12, 4), True),
    (date(2026, 12, 5), True),
    (date(2026, 12, 6), False),
    (date(2026, 12, 25), False),
])
def test_retired_zigbee_tables_are_historical_only(monkeypatch, day, retained, role):
    config = load_source_config()
    config = replace(config, sources=tuple(
        replace(s, stale_policy='status_must_equal_OK', freshness_item='BMS_Comms_Status')
        if s.canonical_name == 'battery.soc_pct' else s for s in config.sources))
    if role != 'original':
        patch = {'required': True} if role == 'required' else {'item_name': 'Replacement_Light'}
        config = replace(config, sources=tuple(
            replace(s, **patch) if s.canonical_name == 'thermal.indoor_illuminance' else s
            for s in config.sources))
    names = daily.REQUIRED_DAILY | set(ROOM_SAMPLE_ITEMS) | {'thermal.north_wall_temperature_c'}
    resolved = [SimpleNamespace(canonical_name=n, table_name='item' + str(i))
                for i, n in enumerate(sorted(names))]
    calls = []
    monkeypatch.setattr(daily, 'fetch_observation_stats',
                        lambda conn, table, *_: calls.append(table) or (0, None, None))
    for name in ('fetch_numeric_series', 'fetch_text_series', 'fetch_freshness_observations'):
        monkeypatch.setattr(daily, name, lambda *_: [])
    monkeypatch.setattr(daily, 'fetch_snow_state_as_of', lambda *_: None)
    result = daily.build_daily_snapshot(object(), config, resolved, day)
    quality = {row['canonical_name']: row['quality'] for row in result['source_quality']}
    for source in resolved:
        active = retained or source.canonical_name not in ROOM_SAMPLE_ITEMS
        if role != 'original' and source.canonical_name == 'thermal.indoor_illuminance':
            active = True
        assert (source.canonical_name in quality) == active
        assert (source.table_name in calls) == active
    assert quality['thermal.north_wall_temperature_c'] != 'ok'
