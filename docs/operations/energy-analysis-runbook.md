# Energy Analysis Runbook

## Evidence order

1. Check timestamp, timezone, freshness, units, and sign conventions.
2. Compare live OpenHAB state with PostgreSQL persistence.
3. Use named, reproducible SQL or report commands.
4. Separate observed facts from forecasts and assumptions.
5. Attach the relevant system epoch.
6. Record a durable conclusion in the relevant repository operations tracker
   only after verification; do not use Hexmem for this workstream.

## Commands

Run from `analytics/`:

```bash
pytest -q
PYTHONPATH=src python3 -m earthship_energy.cli validate-sources --read-only
PYTHONPATH=src python3 -m earthship_energy.cli migrate --dry-run
PYTHONPATH=src python3 -m earthship_energy.cli aggregate --date 2026-08-19 --dry-run
PYTHONPATH=src python3 -m earthship_energy.cli report monthly --format json
PYTHONPATH=src python3 -m earthship_energy.cli report lifecycle --format json
PYTHONPATH=src python3 -m earthship_energy.cli report winter --format json
PYTHONPATH=src python3 -m earthship_energy.cli report modules --format json
PYTHONPATH=src python3 -m earthship_energy.cli simulate \
  --start 2026-07-19 --end 2026-08-20 \
  --reserve-soc-pct 20 --pv-multiplier 1.0 \
  --load-multiplier 1.0 --inverter-efficiency 0.9
PYTHONPATH=src python3 -m earthship_energy.cli import-lynk \
  --file /protected/operator-export.csv --dry-run
PYTHONPATH=src python3 -m earthship_energy.cli record-snow \
  --state snow_cleared --occurred-at 2026-12-01T10:30:00-07:00 \
  --method operator --confidence 1.0 --note "array cleared" --dry-run
PYTHONPATH=src python3 -m earthship_energy.cli export-features \
  --start 2026-08-01T00:00:00-06:00 \
  --end 2026-08-02T00:00:00-06:00 \
  --cadence 15 --output /protected/energy-features-2026-08-01.csv
```

Daily writes are idempotent and confined to `energy_analytics`. Migration and
the initial bounded backfill require the verified backup manifest documented in
`recovery-and-backup.md`. Recurring aggregation first verifies that no schema
migration is pending, then appends a qualified daily revision or updates the
legacy compact analytics rows; it does not rehash the migration backup. Raw
`public.itemNNNN` history is read-only.
For qualified-power days, `aggregate --dry-run` now checks the same seeded
source and bank references as `--apply`. A source-definition edit must be
reconciled against `energy_analytics.metric_sources` before the scheduled
writer; a successful snapshot calculation alone is not release readiness.
Never let the restricted daily writer seed or silently rewrite reference
metadata. Diagnose exact differences read-only, reconcile only reviewed rows
with the owning role, then rerun the restricted dry run before a missed-day
apply.

The separate qualified AC-day command is explicit and unscheduled. It accepts
only a completed America/Denver local day within both the independent AC
evidence cutover and the operator-attested inverter-only period:

```bash
PYTHONPATH=src python3 -m earthship_energy.cli ac-day \
  --date 2026-09-24 \
  --ac-evidence-policy config/ac-evidence.json \
  --power-evidence-policy config/power-evidence.json --dry-run
```

After the first complete day and live stream qualification, the same exact
command may use `--apply` to append a daily AC revision. It checks for pending
migrations, re-reads the topology policy before writing, and never updates a
prior revision. It does not publish a UI value or infer an AC/DC balance.
September 24 was not complete until September 25 06:00Z. The scheduled writer
and v4 UI publisher remained separately gated until the September 27 recovery
and source-evidence review described below.

The `energy-ui-publish` CLI now accepts an optional `--ac-evidence-policy`
only alongside `--power-evidence-policy` and `America/Denver`. With that flag,
it selects bounded latest AC revisions, builds the separate v4 AC section, and
validates the complete payload before the single OpenHAB publication. The
base five-minute service has no AC flag; the installed `zz-qualified-ac.conf`
override now supplies it and publishes v4. A bad latest AC revision must
fail publication, never fall back to an older revision or legacy load estimate.

Use the same read path without a token or OpenHAB write to preview the exact
encoded v4 payload contract and digest:

```bash
PYTHONPATH=src python3 -m earthship_energy.scheduled energy-ui-publish \
  --jdbc-config /home/sat/.config/hex/energy-power-reader.jdbc \
  --power-evidence-policy config/power-evidence.json \
  --ac-evidence-policy config/ac-evidence.json --dry-run
```

The preview emits only schema, AC status/date, byte count and SHA-256, not the
payload body. It does not create an AC revision or publish an Item. An
`unavailable` AC status while the daily table is empty is expected, even if
the completed-day `ac-day --dry-run` passed.

September 27 checkpoint: the September 24 day was requalified immediately
before an append-only `ac-day --apply`. It stored revision ID 1 with payload
SHA-256 `e774316ef29dbf50c0536191ba3c306894ace16e013199b96af714aca4038deb`.
An isolated full restore of all 515 tables, including the first AC revision,
passed at `/home/sat/backups/earthship-energy/full-restore-e66yrzn3/`.
September 25 and 26 then passed strict completed-day dry runs and were stored
as append-only revisions 3 and 4; fresh-process retries inserted no duplicate.
The restricted v4 preview selected September 26 with AC status `observed`.
After reviewed unit installation, the natural 15:15 MDT publisher run emitted
`earthship-energy-ui/v4` to the live OpenHAB Item, showing 6.122461860277783
kWh and 99.947118055556% coverage for September 26. The 00:40 local AC-day
timer is installed and enabled; its first scheduled next-day execution still
requires readback. The v4 `zz-qualified-ac.conf` drop-in overrides the older
v3 `qualified-power.conf`. DC PV and AC load remain separate, with no inferred
energy balance. The recovery point is same-host only and predates revisions 3
and 4; it is not off-host disaster recovery.

Daily PV products include input/output energy, MPPT energy ratio, productive
window and hours, and energy on each side of observed solar noon. Solar noon
is the midpoint of the persisted `Sun_Rise_End` and `Sun_Set_Start` events,
not a forecast timestamp. Battery products use those same persisted astro
events for sunrise/sunset SOC and compare the prior sunset with current
sunrise for overnight drop. Weather includes the daily rain counter converted
from inches to millimeters plus the latest snow event known at the day
boundary.

Dishwasher and Shurflo Items are switch states, not watt meters. Their daily
`active_loads` entries therefore say `measurement=state_only`, report
`state_on_hours`, and leave `energy_kwh` null. Do not infer energy use,
reserve impact, or actual motor/appliance activity from those states alone.

The winter report uses November through March rows only. It includes observed
minimum-SOC median and fifth percentile, reserve-threshold day counts,
consecutive no-full days, the worst contiguous PV deficit and time to the next
99% recharge, required 100/90/80/70/60% capacity scenarios, and an explicit
PV-versus-storage matrix. A window with no winter rows returns no simulated
winter evidence.

`import-lynk --dry-run` validates the complete UTF-8 CSV and reports its
SHA-256 without writing. After review, repeat with `--apply`; the command
refuses pending schema migrations and inserts the batch and all module samples
in one transaction. A byte-identical export is a successful write-free
duplicate. `report modules` then reports per-module current-sharing
deviation, cell spread, temperature, throughput deltas, faults, and exact
import-batch provenance.

`record-snow` validates an aware timestamp, closed state vocabulary,
confidence, and optional JSON evidence in dry-run mode. After operator review,
repeat the exact command with `--apply`. The insert is idempotent and confined
to `energy_analytics.snow_events`; it has no OpenHAB or electrical-control
authority. Inferred shade and kiva producers use the corresponding
observational-event persistence API with method version, confidence, bounded
evidence, and optional operator confirmation.

`export-features` reads PostgreSQL without write privileges and writes a
version-2 CSV at an explicit 5- or 15-minute cadence. Each row includes current
and one-hour-lagged SOC/PV/load state, current outdoor temperature and
irradiance, observed daylight, active dishwasher/pump state when available,
the system epoch, as-of hourly weather and daily PV forecasts, and
confidence-bearing shade/kiva observations. Forecast selection requires
`issued_at <= at`; unavailable forecasts remain explicitly unavailable.
Existing output is not replaced unless `--force` is supplied. The command
prints row count, byte count, and SHA-256 for provenance.

`simulate` is a read-only deterministic replay over compact daily rows. It
requires an explicit half-open date window, refuses any battery/PV/load/weather
day that is not quality-approved, uses the selected epoch's nominal usable
capacity unless overridden, and reports every assumption. The current replay
starts at 100% SOC, so that initial state is explicit in schema
`earthship-energy-scenario/v1`; it must not be mistaken for a forecast of the
actual battery state. `modeled_storage_overflow_kwh` means energy above the
scenario's storage ceiling. It is not an observed curtailment or lost-harvest
estimate.

## PV forecast interpretation

Use the [current array geometry](../architecture/current-system.md#pv-array)
and keep observed controller energy separate from potential array generation.
Household AC load excludes battery charging; system overhead and losses are
not assumed zero. Compare recovery days using original starting SoC, weather
and captured-energy records rather than adding recharge demand onto a PV
forecast. The [PV forecasting contract](pv-forecasting.md) describes shared
thermal/PV weather inputs, source limitations and chronological evaluation.

## Current limitations

- The available Discover four-module epoch begins 2026-07-19. Check the requested
  winter window and the product used. If `report winter` returns
  `insufficient_winter_observations`, keep that finding scoped to its inputs.
  Review [qualified winter evidence](codex-review-workflows.md#winter-battery-review)
  separately. Summer simulations cannot establish winter performance.
- OpenHAB persists on `everyChange`. Long gaps for unchanged state are expected;
  each daily run now materializes raw row counts, first/last observations,
  explicit companion-authorized coverage, stale intervals, and policy evidence
  in `daily_source_quality`. Required battery, Schneider, and weather products
  are downgraded unless their configured BMS/device/timestamp/health companion
  authorizes the interval. Sources without an explicit companion remain
  `freshness_unverified`; a raw value carried across a day cannot authorize
  publication by itself.
- Curtailment and lost-harvest estimates remain unavailable.
- Philips illuminance, occupancy, and temperature Items are linked, persisted,
  and present in the current 21-source provenance contract; inference remains
  Stage 3 work and must begin observationally.

Never mix retired AGM SOC estimates or dormant miner signals into Discover-bank
analysis.
