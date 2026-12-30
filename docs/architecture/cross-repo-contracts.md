# Cross-Repository Contracts

**Evidence snapshot:** 2026-08-20, America/Denver

The numbered findings below retain that historical snapshot, not current runtime
status. The stable contracts later in this document include subsequent verified
deployments; September 20 accounting supersedes the earlier v2-only boundary.

**Canonical tracker:**
[`docs/audit/cross-repo-dependency-inventory.csv`](../audit/cross-repo-dependency-inventory.csv)

## Findings

### 1. The deployed UI is ahead of GitHub

`earthship-ui.service` is active from `/home/sat/earthship-ui` on port 5190.
That checkout is on `main` and is 34 commits ahead of `origin/main`. The live UI
therefore cannot be reconstructed from the current remote default branch.

No Stage 1 reorganization should describe `origin/main` as the deployed UI
until those commits are intentionally reconciled and published.

### 2. The feeder contract has advanced beyond the older handoff context

The live OpenHAB rule `88bd9ec4de` is an enabled correlated owner triggered by
commands to `GoatFeeder_ManualRequest`. The persisted request ledger and result
Item contain completed UI requests. The live rule-script SHA-256 matches
`openhab/rules/feeder-owner.js` in the deployed checkout:

```text
730053e0f3245cb83461e3fe6e3b05d49c8b508631e8cdb4a889c8be8d915978
```

The same owner preserves triggerless `/runnow` execution for legacy Lightning
Goats callers. That compatibility path does not produce a correlated result for
the caller. It must not be reinterpreted as proof that physical feeding
completed merely because OpenHAB returned HTTP 200.

The exact browser write surface is:

```text
Direct bounded commands
- living_room_1_Switch
- living_room_2_Switch
- LED_living_room_1_Switch
- LivingRoomCircadian_Enable

Correlated owner requests
- NightLoadDevice_Request
- GoatFeeder_ManualRequest
- SouthOutlet_ManualRequest
- NightLoadOverride_Request
```

The browser is explicitly denied direct writes to the feeder, SouthOutlet,
override, dishwasher, Shureflo, and goat-camera actuator Items.

### 3. Three deployed household owner rules match the local source exactly

| Live rule | Purpose | Live status | Matching local SHA-256 |
|---|---|---|---|
| `88bd9ec4de` | Feeder owner | `IDLE` | `730053e0...d915978` |
| `hex_southoutlet_cycle` | SOC-gated SouthOutlet/greywater owner | `IDLE` | `512bba06...04f747d` |
| `hex_night_load_override` | Night-load owner | `IDLE` | `e7aed419...1d793` |

The live SouthOutlet rule is triggered by `DCData_Voltage`, `BMS_SOC`, and
`SouthOutlet_ManualRequest`. The live feeder rule is triggered by
`GoatFeeder_ManualRequest`. The live night-load rule is triggered by its two
request Items, `OverrideSwitch`, and a five-minute reconciliation schedule.

### 4. OpenHAB tooling has a version-guard drift

The authenticated live runtime reports OpenHAB `5.2.1`. The deployed UI's
`scripts/openhab-config.mjs` declares `SUPPORTED_OPENHAB_VERSION = '5.2.0'` and
uses exact equality in feeder snapshot preconditions. Any future managed
deployment must resolve and test this guard before applying changes; bypassing
it is not acceptable.

### 5. Mining is dormant in live state

No Item, Thing, rule, process, container, or systemd unit matching Avalon,
Bitaxe, or miner names was found in the live inventory. Mining repositories
contain real control examples, including `Miner_Power`, but they are not part
of the current operating system.

Do not import their telemetry, controls, lost-harvest analytics, or policy into
the active energy architecture.

### 6. AGM logic is absent from live OpenHAB but retained in PostgreSQL history

No live AGM-derived Items or rules were found. PostgreSQL's historical
`public.items` mapping still contains `BatterySoC_Calculated`,
`BatterySoC_CoulombCounter`, `Battery_Remaining_Ah`, and related AGM-era helper
Items. This is historical evidence, not current battery authority.

The live battery authority path is Discover/Schneider telemetry, including
`BMS_SOC`, `BMS_Comms_Status`, `DCData_Voltage`, and `DCData_Current`.

### 7. PostgreSQL is already the quantitative system of record

The OpenHAB JDBC database is PostgreSQL 16.14. The database timezone is UTC;
the house and OpenHAB runtime use America/Denver. At this snapshot it contains:

```text
public:        418 base tables
thermal_intel:   3 base tables
```

OpenHAB uses `public.items` to map Item names to per-Item history tables. The
timezone split makes local-day and DST tests mandatory before Stage 2 daily
aggregations.

No general energy analytics schema exists yet. `thermal_intel` is a focused
thermal-shadow subsystem and must not be conflated with the planned energy
analytics namespace.

### 8. External feeder consumers remain compatibility requirements

`lightning_goats_V2` and `middlware` both read `FeederOverride` and call:

```text
POST /rest/rules/88bd9ec4de/runnow
```

The local `lightning_goats.service` points at `/home/sat/bin/middleware`, but it
is disabled and inactive; port 8090 is closed. A deployment elsewhere cannot be
excluded from this host, so compatibility must remain until explicitly
resolved.

A newer repository, `lightning-goats/lightning-goats`, is an important
additional consumer omitted from the original repository map. Its standalone
Rust backend has implemented a serialized feeder ledger and ambiguous-outcome
handling, but its own status document says the existing LNbits production stack
remains authoritative and real canary/cutover work is still pending. It reads
`FeederOverride`, optionally reads a temperature Item, and calls a configured
OpenHAB rule's `/runnow` endpoint.

### 9. Existing scheduling must be extended, not duplicated

The user scheduler already runs:

- `openhab-sanity.timer` every ten minutes;
- `forecast-json.timer` every two hours;
- `forecast-intel.timer` daily;
- Hexmem ingest, snapshot, and outcome timers.

Stage 5 must audit and reuse these jobs before adding the proposed energy timer
set. The current system timer inventory contains no `energy-*` timers.

## Ownership and safety rules

1. BMS, inverter, charger, and protection hardware remain electrical safety
   authority.
2. OpenHAB owns live household integration and bounded deterministic actions.
3. PostgreSQL owns quantitative history.
4. `Solar_PV` owns canonical engineering meaning and cross-repository contracts.
5. Hexmem owns durable semantic conclusions, never telemetry or authorization.
6. `earthship-ui` presents state and sends only bounded/direct or correlated
   owner requests.
7. External feeder systems may use the preserved OpenHAB rule contract, but
   energy optimization may not alter feeding semantics.

## Stage 1 entry conditions

Stage 1 may reorganize `Solar_PV` documentation without changing live
interfaces. Before any later shared-interface change:

- reconcile or explicitly preserve the 34 deployed UI commits not on
  `origin/main`;
- fix and verify the OpenHAB 5.2.1 version guard in a separately approved UI
  change;
- preserve rule `88bd9ec4de`, `FeederOverride`, and the correlated feeder owner;
- resolve whether any external `lightning_goats_V2` or `middlware` deployment
  remains active;
- treat the standalone Rust Lightning Goats cutover as a separate program;
- preserve AGM PostgreSQL history while preventing AGM logic from appearing
  current;
- avoid duplicate scheduler ownership.

## Reproduction notes

The inventory used account-wide GitHub repository and code searches, shallow
temporary checkouts for evidence-bearing repositories, the deployed
`/home/sat/earthship-ui` checkout, authenticated read-only OpenHAB REST calls,
sanitized UI proxy reads, read-only PostgreSQL transactions, and read-only
systemd/process/container inspection.

No OpenHAB write endpoint, rule `/runnow` endpoint, database mutation, service
state change, or physical action was used.


## Stable energy analytics UI boundary

`Solar_PV` owns PostgreSQL analytics and currently publishes the closed
`earthship-energy-ui/v4` payload every five minutes, preserving v3 qualified
power accounting and adding a separately dated AC observation. The v1/v2/v3
reader preceded September 20 v3 activation; v4 reader support preceded the
September 27 AC publisher release. All four versions remain accepted.
OpenHAB hosts one observational String
Item, `Energy_Analytics_JSON`. `earthship-ui` consumes that Item through its
existing REST/SSE store, rejects payloads at or above 16 KiB and evidence older
than 15 minutes, and exposes no control from the analytics surface. Unknown
data remains explicit rather than becoming zero.

Historical version 2 preserves every version 1 field and meaning, and adds two nullable
battery fields sourced from the latest persisted `daily_battery` row:
`latestDepthOfDischargePct` is the 0--100 daily SoC range, and `latestEfc` is
the nonnegative daily energy-throughput EFC. Both are populated only when that
battery row has `quality=ok`; otherwise they are null and battery status is
degraded (or unavailable when there is no daily row). This remains
observational evidence, not a health measurement or an action authority.

Version 3 selects bounded latest revisions from `daily_power_snapshots`, never
falling back to legacy daily power totals. Its accounting object carries policy
`qualified_power_evidence_v1`, actual collection cutover, requested date window,
present/missing day counts, coverage and latest revision identity. EFC describes
observed qualified throughput in that window, not complete lifetime use. Legacy
cumulative EFC, unqualified AC-load balance and unsupported winter estimates are
withheld. A valid empty series exposes WAITING / No daily data with null totals.
The first natural completed-day write is due September 21; deployment does not
prove full-day coverage or improved accuracy. Exact UI contract and activation
receipts are in earthship-ui `docs/operations/2026-09-20-qualified-energy-ui-contract.md`
and `2026-09-20-power-production-activation.md`.

For contract rollback, restore the publisher first and verify its payload before
removing corresponding reader support. Preserve persisted revisions and history;
never silently label legacy totals as qualified accounting.

The publisher is the only state writer and may call only
`PUT /rest/items/Energy_Analytics_JSON/state`. The Item definition is now file-owned
from earthship-ui `openhab/file-config/items/energy-analytics.items`, installed at
`/etc/openhab/items/energy-analytics.items`. The old receipt-bound managed tool
refuses this noneditable resource; it cannot take ownership back through REST.
File-to-managed-to-file rollback was rehearsed for this Item with exact state
restore, unchanged JDBC mapping/history and no control changes. All other provider
transfers require their own inventory and verification; this does not qualify a
full restart or protected-control recovery.
This contract does not rename or reinterpret any feeder, greywater, night-load,
forecast, thermal, AGM-history, BMS, inverter, or charge-controller interface.

### Inverter-output evidence: historical candidate and live v4 boundary

The September 23 candidate checkpoints below are historical, not current
activation state. The live-release subsection supersedes their staging-only
statements without changing the separate AC/DC accounting boundary.

The operator reports that all current household AC loads are inverter-served,
with no bypass or generator supplementation. This is a current topology report,
not evidence that earlier or future intervals share it. The existing
`Power_Evidence_JSON` three-field stream and `earthship-energy-ui/v3` load
withholding contract remain unchanged.

The proposed independent `Inverter_AC_Evidence_JSON` stream has basis
`inverter_output`, not `household_load`. Solar-PV's source-only strict reader
accepts it separately, preserves invalid-row and sequence barriers, and
requires both actual collection cutover and an explicitly finite confirmed
inverter-only topology period. It returns qualified inverter-output intervals,
not energy balance or load totals. No policy period, production Item, reader
activation, daily consumer or UI contract promotion is established by this
code. A period must be recorded from evidence and bounded to avoid silently
backdating or indefinitely extending the operator's current assertion.

The subsequent source-only `ac_policy.py` adds an exact secret-free policy
loader for the new Item. It resolves the physical JDBC table from the live
Item inventory, rejects duplicate/malformed keys and a topology start before
the evidence cutover, and admits only whole, already-finished Denver-local
days inside the declared topology period. Even if the operator elects an
open-ended attestation, each reader call receives the finite end of one
completed day. The operator's renewal/expiry preference, actual policy file,
daily consumer, stored-revision policy and v4 UI contract remain separate
activation work. The current v3 UI must continue withholding load totals.

The next source-only read path resolves both exact Item identities, then
integrates the qualified inverter-output intervals for one eligible day. It
also reports MPPT DC output and AC output only over their common observed
intervals, with separate coverage. It deliberately returns `balance_kwh:null`:
MPPT output is DC and inverter output is AC, so their subtraction is not a
household energy surplus, battery contribution or conversion-loss measure.
No daily revision, scheduled job, load UI value or balance claim is enabled
by this reader. A versioned daily store and UI reader-first contract are
required before publication.

On September23, the operator explicitly chose for the current
inverter-only/no-bypass/no-generator topology report to remain valid until
they report a change. The checked-in, secret-free AC policy starts at
`2026-09-23T20:55:12.284000Z`, the first durable unavailable barrier of the
new evidence stream, never before it. It has no fixed expiry; each accounting
read is still bounded to one completed local day. A reported topology change
requires ending the policy at the actual change time before later days are
qualified. The partial September23 day is ineligible; the earliest candidate
full day is September24 after its Denver-local end on September25 at06:00Z.
This policy file is not wired into the scheduled job or v3 publisher, so its
presence does not publish load or balance.

### Live qualified AC publication — September 27–30

The September 27 guarded release enabled the separate user-level
`energy-ac-day.timer` (nominal 00:40 America/Denver) and the existing
five-minute publisher's `--ac-evidence-policy` path. The AC writer appends
completed, topology-qualified observations to `daily_ac_snapshots`; the
restricted publisher selects validated latest revisions and emits v4.
It is not an unscheduled or default-off candidate now.

V4 retains every v3 field and adds one exact `acLoad` object with policy,
cutover, topology interval, status and a separately dated latest observation.
The observation includes original local-day bounds, observed kWh, coverage
and immutable revision identity. It is not extrapolated to fill missing
intervals. Zero coverage is unavailable, never zero load. The v3-compatible
`energy.latest.loadKwh` stays null, and `accounting.loadStatus` remains
`ac_load_evidence_unqualified`: a separate AC day must not become a DC/AC
balance or silently inherit the latest power-snapshot date. Open-ended
topology attestation remains valid only until the operator reports a change;
each read is still bounded to an already completed local day.

September 30 read-only verification matched the live v4 observation to the
restricted stored revision for September 29: ID 9, SHA-256
`8d854640a75fba586de9d75f93eb49a0d2b978f701c1cdafc3c5dccd47c97e37`,
5.205524469722256 kWh and coverage 0.9999640625000095. The natural AC writer
completed at 00:41:31 MDT and the 09:15 publisher exited zero. The strict
stored-payload encoder, revision clock, window bounds and published values
all agree; cross-domain balance remains withheld. This is current writer/
publication continuity, not off-host recovery, new topology or a control grant.
See earthship-ui `docs/operations/ac-load-ui-v4.md` for the contract and
activation receipts. Roll back the publisher before removing reader support;
never prune or relabel qualified revisions as part of a contract rollback.


## Shared solar forecast plan

**Planned interface, 30 December 2026.** The [earthship-ui master goal](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/Earthship-Solar-Thermal-PV-and-Shades-Master-Goal.md)
owns implementation scope. Consult the [PV forecasting guide](../operations/pv-forecasting.md#shared-weathernext-plan)
for the paired replay and electrical acceptance checks.

- `earthship-ui` selects WeatherNext inputs and owns one site sunlight
  calculation. Its PV and glazing consumers use the same immutable resource
  and scenario on every overlapping interval. Plane-specific effects stay
  downstream. The UI displays issued values.
- `Solar_PV` owns the electrical inventory, measurement definitions and
  analytics checks. Consume published forecasts with their original evidence.
  Do not fetch WeatherNext or reconstruct sunlight in the analytics reader.
- For a future joint comparison, retain the parent issue, `solar_resource_id`,
  scenario, source intervals, model versions, validity and coverage. A missing
  or mismatched reference makes the joint comparison unavailable. Independently
  valid legacy products retain their original meaning and expiry.
- Treat these as planned fields. Preserve existing payloads, original hashes,
  meter boundaries and historical readers. Any schema change needs a versioned
  producer and compatible readers before activation. Forecast availability
  confers no authority to operate equipment.

## Forecast detail input boundary

`Solar_PV` forecast snapshot capture supports exactly integer versions 1 and 2
of the OpenHAB forecast-detail payload. Version 1 snapshots retain
`forecast_version: 1` provenance. Version 2 snapshots retain
`forecast_version: 2` plus a validated, independent copy of
`temperatureAdjustment`; their metric values are the published corrected
forecast and must not be treated as raw Open-Meteo values or corrected again.

Both versions preserve `generatedAt` as the forecast issue time, the published
target timestamp as its validity time, and the existing snapshot persistence
key `(source, issued_at, valid_for, metric)`. Capture rejects malformed versions,
metadata, timestamps, and non-finite or nonnumeric recognized metric values
before persistence. The evidence inventory above remains the historical
2026-08-20 snapshot; this supported-input statement makes no deployment or
fresh-history claim.

## BMS auxiliary receipt ordering — September 30, 2026

The default-off auxiliary daily-quality and current-health consumers use the
Earthship `bms_aux_evidence.validate_receipt_successor` validator. Recording
clock precision is one millisecond; two independently advancing native channels
may share it. Admission requires strictly ordered durable timestamps, one
epoch, contiguous sequence and a changed snapshot whose changed valid fields
carry genuinely newer native observations at that clock time. Duplicate or
conflicting observations, regressing clocks and same-clock epoch changes fail
closed. No source timestamp or expiry is extended, and unavailable barriers
remain unqualified. The JSON basis, schema, field names and UI contract are
unchanged. Deploy the matching Earthship supporting library before opting in;
missing support must not fall back to BMS device presence or held numeric data.

The real September 29 assessment passes all 13 settled native-temperature
changes against the derived Fahrenheit Item, but native coverage gaps still
make its daily quality partial. Current health is separately assessed from two
fresh original receipts; it is not evidence that a full day is complete. Eighty
affected cross-repository tests pass, including actual restricted PostgreSQL
and UI/sanity consumers. No production opt-in or control was activated.

### Source-only current forecast acquisition and UI v5 successor

The2026-10-24 repair adds a read-only current-product adapter and distinct
namespaced snapshot families for WeatherNext selected weather v3, component daily
PV v4 and household energy potential v1. Existing forecast metrics, feature-export
populations and all legacy accounting/AC/epoch semantics remain unchanged. The
closed UI v5 forecast is an explicit opt-in after compatible readers deploy;
publication defaults to v4. Source code alone is not activation evidence. See
`docs/operations/current-forecast-analytics-v5.md` for original provenance,
append-only writer, product-specific expiry, reader-first rollout and rollback.
