# Scheduled Energy Jobs

The analytics scheduler is user-scoped systemd. OpenHAB remains responsible
for raw collection and deterministic electrical safety. Maintenance jobs read
raw history and write only `energy_analytics` or private files below
`~/.local/state/earthship-energy`. The dedicated UI publisher reads bounded
analytics and writes only `Energy_Analytics_JSON`. No energy job invokes Codex,
writes Hexmem, or controls hardware.

| Unit | Cadence | Purpose | Inputs | Outputs | Invokes Codex? | Severity handling | Manual run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `energy-data-quality` | hourly at :20 | Check source inventory, current required-source health, previous-day quality-approved aggregate, forecast age | JDBC config, source contract and freshness companions | structured journal JSON; actionable pending event | No | Routine / Interesting / Actionable | `systemctl --user start energy-data-quality.service` |
| `energy-forecast-snapshot` | every 2 hours at :10 | Preserve the current additive OpenHAB forecast with issue/valid timestamps | `Forecast_10Day_JSON`, JDBC config | deduplicated `forecast_snapshots` rows | No | nonzero exit on malformed/unavailable input | `systemctl --user start energy-forecast-snapshot.service` |
| `energy-daily-aggregate` | 00:20 local | Idempotently materialize the previous local day | raw JDBC history, source/epoch contracts | four daily tables plus source quality | No | nonzero exit; pending migrations refuse the run | `systemctl --user start energy-daily-aggregate.service` |
| `energy-ac-day` | 00:40 local | Qualify and append the previous Denver day's inverter AC output | validated AC Item history and checked-in evidence policies | append-only `daily_ac_snapshots` revision | No | nonzero exit; incomplete or unqualified day refuses the run | `systemctl --user start energy-ac-day.service` |
| `energy-backup-check` | Sunday 03:30 | Check restore evidence freshness and archive readability | verified backup manifest/archive | structured result; actionable pending event | No | current same-host-only backup remains Actionable | `systemctl --user start energy-backup-check.service` |
| `energy-monthly-report` | first day 07:15 | Prepare the previous month for human/Codex review | compact daily products | private versioned JSON plus pending-review event | No | Interesting means review is pending | `systemctl --user start energy-monthly-report.service` |
| `energy-ui-publish` | every 5 minutes | Publish a closed observational v4 UI snapshot | quality-approved analytics products and latest qualified AC revision | `Energy_Analytics_JSON` state only | No | nonzero exit; no write after validation failure | `systemctl --user start energy-ui-publish.service` |

The existing `openhab-sanity.timer` continues to own ten-minute live Item,
rule, algorithm, and persistence health. The existing `forecast-json.timer`
continues to refresh the OpenHAB/UI forecast every two hours. The analytics
snapshot runs afterward and does not replace either job.

The `energy-ui-publish` job emits `earthship-energy-ui/v4` after the September
27 qualified AC release. AC load is a separate observed inverter-output
figure, valid under the operator's inverter-only topology attestation; the UI
must not subtract it from DC PV. A missing or invalid latest AC revision
must not silently fall back to older data. The first natural AC writer run
has since been observed: September 28 at 00:41 MDT appended the September 27
day as revision 7, and the September 29 natural run appended the September 28
day as revision 8; both exited zero. At the September 29 readback the live v4
Item selected revision 8 with 4.0010307955555735 kWh observed inverter AC
output and 99.99622569444493% coverage. The next 00:40 timer is enabled and
waiting. Off-host recovery and the separately flagged switch-state quality
rows remain open; this result does not turn AC output into a DC/PV balance.

The same release restored forecast capture from the real version-2 detail
payload: the attended run succeeded and stored 1,446 rows with issue time
2026-09-05T13:45:29Z. The publisher then reported a current forecast. Both
existing timers remained enabled and were restored active. The unrelated
`daily_source_quality_not_ok` warning remains; the capture gap was not backfilled.

The hourly health check resolves every required source and its persisted
companion. BMS status/device-present states must be healthy, Schneider update
timestamps must be no more than 120 seconds old, and the weather health state
must be `OK`. A missing companion, invalid timestamp, stale update, or
non-healthy state is Actionable. The daily aggregate checkpoint only advances
when battery, PV, load, and weather rows all have `quality=ok`.

The forecast snapshot timer also checks at 06:45 America/Denver, five minutes
after `forecast-intel.timer` issues its morning forecast, in addition to its
two-hour `:10` checks. The two-hour cadence previously skipped the 06:40
issue before the next weather-JSON refresh; OpenHAB JDBC retained that issue
but `energy_analytics.forecast_snapshots` did not. The capture writer is
append-only and ignores duplicate `(source, issued_at, valid_for, metric)`
keys. A late or failed morning producer must be reported as an uncaptured
origin, not silently represented by a preceding or following revision. After
installation, verify the next **natural** 06:45 capture has the same issue
timestamp and values as the 06:40 OpenHAB prediction/forecast receipt before
using it in historical tuning. No manual forecast producer run is required.

## Installation and status

Reviewed units live in `deploy/systemd/user/`. Production expects the repo at
`/home/sat/Solar_PV`:

```bash
install -m 0644 deploy/systemd/user/energy-* ~/.config/systemd/user/
install -m 0644 deploy/systemd/user/energy-ui-publish.service.d/zz-qualified-ac.conf \
  ~/.config/systemd/user/energy-ui-publish.service.d/zz-qualified-ac.conf
systemctl --user daemon-reload
systemctl --user enable --now energy-data-quality.timer \
  energy-forecast-snapshot.timer energy-daily-aggregate.timer \
  energy-ac-day.timer \
  energy-backup-check.timer energy-monthly-report.timer \
  energy-ui-publish.timer
systemctl --user list-timers 'energy-*'
```

Inspect a run with:

```bash
systemctl --user status energy-data-quality.service
journalctl --user -u energy-data-quality.service --since today
journalctl --user -u 'energy-*' --since '7 days ago'
```

Each service uses `flock --nonblock` under `%t`, has a bounded timeout, a
private umask, and writes structured JSON to journald. Exit `10` means
Interesting and exit `20` means Actionable; relevant units declare those
statuses successful so expected review events do not look like crashes.
Unexpected failures remain failed units in journald.

## Pending investigations and Codex

Actionable quality/backup results and monthly review requests are durable,
deduplicated JSON below:

```text
~/.local/state/earthship-energy/pending-events/
~/.local/state/earthship-energy/reports/YYYY-MM/energy-monthly.json
~/.local/state/earthship-energy/reports/YYYY-MM/qualified-power-monthly.json
```

The monthly job writes one of these reports. With `--power-evidence-policy`
it runs `report power` and writes `qualified-power-monthly.json`. Otherwise
it runs `report monthly` and writes `energy-monthly.json`. Check the pending
event and report digest before comparing months.

Codex processes these during an attended review and verifies the conclusion
from the named report/query. Routine timer results remain in
PostgreSQL/journald. AI downtime cannot stop telemetry, aggregation, or safety.

## Backup limitation

The September 27 archive is checksum- and restore-verified but resides on the
same host and filesystem as PostgreSQL. The backup checker intentionally emits
Actionable until an encrypted off-host or separately mounted destination is
provided and verified. It does not claim disaster recovery and does not copy
data to an operator-unapproved destination.

## Disable and rollback

For a contract-only rollback, restore the publisher to v1 first and verify
`Energy_Analytics_JSON` contains a valid v1 payload. The dual-version reader
can remain deployed safely; remove its v2 support only after publisher
rollback is confirmed. Keep daily rows and publication evidence intact.

```bash
systemctl --user disable --now energy-data-quality.timer \
  energy-forecast-snapshot.timer energy-daily-aggregate.timer \
  energy-ac-day.timer \
  energy-backup-check.timer energy-monthly-report.timer \
  energy-ui-publish.timer
systemctl --user daemon-reload
```

Disabling timers stops future runs without deleting analytics, reports, or
evidence. Unit removal is optional and should be done only after comparing the
installed files with the reviewed repository copies. Database products remain
rebuildable and raw `public.itemNNNN` tables are never modified.
