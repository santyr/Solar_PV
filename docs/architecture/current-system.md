# Current Earthship Electrical System

**Evidence baseline:** 2026-08-20 Stage 0 audit, supplemented by the
2026-08-19 operator handoff where explicitly labeled.

## Electrical topology

```text
PV array -> Schneider MPPT 60-150 -> 51.2 V DC bus
                                         |
4 x Discover AES 48-48-5120-H -> Lynx Power In -> XW Pro 6848 -> 120/240 V loads
          |
          +-- AEbus -- LYNK II -- Xanbus -- XW Pro / MPPT / InsightHome
```

The four Discover modules operate in parallel. Each is 100 Ah / 5.12 kWh; the
bank is 400 Ah / 20.48 kWh nominal. Discover BMS limits and protection are
authoritative. Schneider devices provide inversion, charging, supervisory
protection, and local telemetry.

**Operator confirmation, 2027-01-01.** The generator is not wired into the
house. Credit no generator supply or generator charging in household
autonomy, recovery or maintenance plans. The [five-module expansion plan](../operations/five-module-expansion.md)
is pending. Preserve the installed topology and capacity until verified.

## DC distribution fuse conversion — October 2026 record

The installed DC bus is a **Victron Lynx Power In M8** (LYN020102000):
four occupied front battery connections, with the Schneider inverter's
existing 4/0 cables on a side bus connection as recorded in the completed
Discover upgrade. In October the operator reported modifying the Power In to
hold four **Victron CIP138125020 125 A / 80 V MEGA fuses** on the individual
positive battery branches using a published community conversion approach.
The operator reports **under $8 for nuts, bolts and washers**. Fuse acquisition
cost and final all-in cost have not been separately verified.

**Evidence boundary:** modification was last reported in progress, never verified here as
installed/energized or signed off as adequate DC fault protection. Exact
125 A / 80 V fuse breaking capacity, combined parallel-bank prospective
fault current, breaker/fuse coordination, terminal torque, modified enclosure
and main DC fuse arrangement remain open safety checks. A 125 A / 80 V label
alone does not establish adequate fault interruption for four LiFePO4 modules.
Do not count this as completed protection until the commissioning evidence
exists. The 2026-10-26 manufacturer-source engineering review found that
**125 A / 80 V is compatible with the anticipated source/loading current and
voltage, but safe short-circuit interruption by CIP138125020 is NOT VERIFIED**.
Discover publishes **3.8 kA (100 ms)** fault contribution *per module*; a
three-peer backfeed into one faulted branch or four-module bus fault may exceed
the interrupt capability commonly associated with MEGA fuses. Schneider's
XW Pro guide additionally requires **current-limiting protection where the
aggregate contribution exceeds 10 kA for a PDP with its 10 kA DC breaker**.
**New October 26 operator photos establish an installed 250 A
Schneider-pattern inverter DC breaker**, marked `ALM 250` and
`INV 1 DISCONNECT`, visually matching the official **Schneider
865DCBRK250 (250 A / 160 VDC)** product photo. The surrounding 60 A PV
and 80 A MPPT DC breakers, 60 A Square D AC input/bypass/output
breakers, and interlock strongly indicate an XW PDP-family enclosure.
The lower AC breakers visibly say `10 kA 120/240V~`; **that label
does not establish DC interruption**. Schneider's PDP DC breaker is
separately stated as 10 kA DC by the XW Pro guide, but exact installed
main-breaker part-number and PDP nameplate remain visually unconfirmed.
No separate current-limiting main fuse can be identified in these
photos, although one might be elsewhere.

Additional October 26 evidence connects the Victron 80 V ceramic
MEGA family with Zeeman's ANMH series, whose OEM datasheet states
**2 kA at 80 VDC**. This remains a **provisional rather than a
Victron-issued interrupt rating for exact SKU CIP138125020**. Given
the Discover per-module 3.8 kA (100ms) published fault contribution
and potential multi-module cross-feed, **do not treat this modification
as verified high-fault-current branch protection**. Branch-cable 3 AWG
ampacity (e.g. 100 A at 75°C under conventional NEC Table 310.16
conditions) also needs review against the proposed 125 A fuse. **A correctly rated and coordinated
high-AIC branch protection system would be safer; this specific MEGA
conversion is not cleared for fault-protection service.** See
[Lynx M8 MEGA-fuse modification and engineering review](../operations/lynx-power-in-m8-mega-fuse-conversion.md).

### Discover 950-0074 cable and factory fusing baseline (operator clarification)

The operator confirms the four branch cable pairs are **Discover
950-0074**, each one positive/negative **3 AWG 2.0 m Amphenol SurLok
to M8 ring** set. They are cable assemblies intended for installs
**without** Discover's combiner, not cables incorporating individual
fuse links. The independent [Discover Combiner 950-0049 manual
805-0055](https://discoverbattery.com/s4x_files/resources/805-0055-aes-rackmount-battery-module-combiner-manual.pdf)
uses these same-size **3 AWG** branches with **100 A fast-acting,
20 kAIC fuses** (service fuse **CHNBEL LET-200-100 A**). This is a
manufacturer engineering reference for reassessing the current
**125 A / 80 V MEGA** idea: the latter is **not equivalent** in DC
fault interruption and should **not** be declared approved. A 100 A
Class T 160 VDC / 20 kA fuse and separately rated 100 A holder is
one possible engineered substitute, **not a drop-in Lynx M8 fuse**;
maintaining the factory M8 cable terminals may require different
listed holder/interconnect hardware. See [detailed comparison
and procurement gates](../operations/lynx-power-in-m8-mega-fuse-conversion.md).

## Verified component inventory

| Component | Current state | Evidence status |
|---|---|---|
| Battery | 4 × Discover AES Rackmount 48-48-5120-H, LiFePO4 | Heated variant confirmed by operator, 2027-01-01 |
| Bank | 400 Ah / 20.48 kWh nominal | Model/count and live Schneider bank capacity |
| BMS gateway | LYNK II, AEbus battery side, Xanbus Schneider side | Commissioning record and live telemetry |
| Inverter | Schneider XW Pro 6848 NA, split phase | Live Thing/telemetry and repository record |
| Inverter DC breaker | 250 A Schneider-pattern breaker (likely 865DCBRK250, 160 VDC) in XW PDP-family enclosure | Operator photo 2026-10-26; exact device ID and additional current-limiting protection not yet verified |
| Charge controller | Schneider MPPT 60-150 | Live Thing/telemetry and repository record |
| PV array | 12 × Qcells 350 W modules, 4.2 kW DC | Operator transcription from original quote, 2026-08-20 |
| Gateway | InsightHome / InsightLocal | Live Schneider integration |
| Automation | OpenHAB 5.2.1 | Authenticated live REST, 2026-08-20 |
| Persistence | PostgreSQL 16.14, database timezone UTC | Read-only live query, 2026-08-20 |
| House timezone | America/Denver | Live runtime |

Recently observed firmware from the 2026-08-19 operator handoff—not re-read
from device management during Stage 0—is battery `4.11.1.0`, LYNK II
`2.7.0.0`, LYNK ACCESS `2.7.0.0`, and XW Pro `2.04.00bn29`. Re-verify
these values before firmware-dependent work.

## PV array

- Twelve Qcells 350 W modules: **4.2 kW DC**.
- The array, XW Pro inverter, and MPPT charge controller were installed on
  **2021-08-06**.
- Panel tilt: **57.4° above horizontal**, from the operator's phone
  inclinometer measurement on **2026-10-15**. The instrument read **32.6°**
  with **90° representing horizontal**, so the conversion is `90 − 32.6`.
- Array azimuth: **approximately 165° clockwise from north** — about
  **15° east of south**, reported by the operator on **2026-10-15**.
- The tilt was chosen to maximize **December solar gain**.
- Snow is manually cleared promptly.

The repository used 4.2 kW consistently from its first README through early
2026. Commit `18f6f03` changed it to 4.8 kW as part of a broad prose rewrite,
without supporting evidence. The operator subsequently checked the original
quote and transcribed 12 Qcells modules at 350 W each, independently resolving
the total to 4.2 kW. Accordingly, 4.8 kW is rejected as unsupported.

The exact Qcells module model, series/parallel string configuration, conductor
details, and cold-voltage calculation remain **unverified evidence gaps**. The
count, per-module quote rating, total rating, and installation date are
operator-sourced original-quote facts; they have not been checked against a
quote image or field nameplate in this repository.

The azimuth is an approximate operator report; it is not a surveyed true-north
measurement. This geometry supports a provisional plane-of-array forecast.
See [PV forecasting and measurement boundaries](../operations/pv-forecasting.md)
for how potential solar production differs from captured controller energy.

## Telemetry and automation

OpenHAB consumes Discover/Schneider data through local interfaces including
Modbus TCP. Current battery authority includes `BMS_SOC`,
`BMS_Comms_Status`, `DCData_Voltage`, and `DCData_Current`. PostgreSQL
stores quantitative OpenHAB history using `public.items` and per-Item tables.

On September 23, 2026, the operator confirmed that all current household AC
loads are served by inverter output, without bypass or generator supplementation.
The confirmation has no historical start timestamp or automatic future-change
detector. The operator subsequently chose to keep it valid until reporting a
topology change. Qualified AC accounting begins at the new evidence stream's
September 23 20:55:12.284Z cutover, not an inferred earlier topology, and each
read is bounded to one already completed local day. A reported change must end
that confirmed period before later days are qualified.

On **2026-10-15**, the operator also confirmed that the only current DC
loads relate to the battery and solar-PV system. Household consumption can
therefore use qualified inverter AC output within the existing topology
attestation. Battery charging is storage, not household consumption. System DC
overhead and conversion losses remain unmeasured and must not be set to zero.
This report describes current topology, not a retroactive historical guarantee.

OpenHAB may observe, alert, and execute bounded deterministic owner rules. It
does not replace BMS/inverter protection. The current browser sends only its
documented direct light/circadian commands and correlated owner requests; see
[cross-repository contracts](cross-repo-contracts.md).

## Software ownership

| Owner | Responsibility |
|---|---|
| Solar_PV | Engineering meaning, current architecture, history, roadmap |
| OpenHAB | Live integration, Items, Things, bounded automation |
| PostgreSQL | Quantitative telemetry and analytics |
| Codex | Evidence-backed analysis, implementation, reporting |
| Hexmem | Durable semantic conclusions with provenance |
| earthship-ui | Tablet-first presentation and bounded requests |

Mining is not active. AGM logic is historical. Neither belongs in current
telemetry, controls, policy, or UI.

## Observational learning lifecycle — September 19, 2026

At the September 19 release the energy_analytics migration ledger was1–4.
Existing06:40 forecast
intelligence captures immutable advisory decisions/publication results through
a dedicated insert-only role, and assesses only fully completed20:00–11:00
trough windows using atomic BMS receipt history. Assessment cutover is
2026-09-20T00:48:40Z. A separate restricted assessor may append outcome/selection
records but cannot write raw telemetry. Original daily/forecast data fingerprints
and learned model state were unchanged at release. The old prematurely scored
trough-error display was retired to UNDEF pending qualified samples.

Temperature receipt collection and qualified hourly temperature learning were
also activated, using model/ID-bound observations and original receipt expiry.
Neither release changes BMS/Schneider safety authority, household controls,
advisory thresholds, notification policy, or everyChange persistence. First
natural captured origins/completed outcomes and qualified hourly updates still
require observation; installation is not a claim of learned improvement or
causal reward. See earthship-ui's September19 activation receipts.

## Qualified accounting and configuration ownership — September 20, 2026

The live migration ledger is now 1–5. Explicit qualified daily accounting,
five-minute v3 UI publication and hourly data-quality checks use restricted
writer/reader roles and the actual September 20 collection cutover. Latest
qualified revisions remain separate from legacy estimates; unknown energy is
not zero and observed period EFC is not lifetime use. The table is empty before
the first natural completed-day write on September 21. Qualified monthly
reporting is enabled on the existing timer, first due October 1; it preserves
legacy reports and emits a distinct file. See
[qualified monthly reporting](../operations/2026-09-20-qualified-monthly.md).

OpenHAB configuration policy is now staged, Git-owned file-first. Only the
observational `Energy_Analytics_JSON` Item has completed file-provider migration
and rollback rehearsal. Its publisher remains the only state writer. The
prepared JDBC persistence file is not deployed; change-only managed persistence
remains authoritative. Full configuration/role recovery and protected-control
restart/rollback are still open gates. Off-host backup destination remains
operator-deferred; a same-host database restore is not disaster recovery.

## Known current gaps

### Current accounting checkpoint — September 30, 2026

The September 19/20 lifecycle paragraphs above retain their release-time
state. The separate AC writer and v4 publisher were activated September 27,
and both completed naturally on September 30. The restricted stored revision
and live v4 Item agree on September 29 inverter output: revision 9,
5.205524469722256 kWh and 99.996406250001% qualified coverage. Its independent
day/window/revision provenance is carried in `acLoad`; v3-compatible load and
DC/AC balance fields remain withheld. This is observed available-interval
inverter output under the current topology attestation, not a full-day
extrapolation, battery contribution estimate or conversion-loss calculation.
See [the current shared boundary](cross-repo-contracts.md#live-qualified-ac-publication--september-2730).

The observational configuration migration has also advanced beyond its
September 20 checkpoint. Consult earthship-ui's live ownership inventory and
canonical outstanding tracker for each verified file-owned resource; the
earlier claim that only the Energy Item migrated is historical. Full protected-
control recovery and the remaining attended cutovers are not established by
an observational provider rehearsal. Off-host backup remains explicitly
operator-deferred; do not reopen it as an unanswered destination question.

### Remaining physical and operational evidence

- Capture the original PV quote or field nameplates; verify the exact Qcells
  model and string configuration.
- Re-verify firmware before firmware-sensitive maintenance.
- As of 2026-09-05, the general `energy_analytics` schema and reproducible daily
  products are established. Read-only production verification found 48
  `daily_battery` rows from 2026-07-19 through 2026-09-04 with minimum/maximum
  SoC, daily SoC range, daily EFC, and cumulative EFC. Publication of the two
  additional daily-use fields in the v2 UI payload was verified after
  reader-first deployment on 2026-09-05; values match the persisted day/epoch.
- Keep deployed earthship-ui commits reconciled with its remote before shared
  contract work; both repositories were merged and pushed for the September 5 release.
- Verify whether any external legacy Lightning Goats deployment remains.

### Staged current forecast analytics repair (2026-10-24)

A separately isolated source successor adds read-only current-product acquisition,
append-only namespaced snapshots and reader-first UI v5 forecast support. It does
not change deployed providers, scientific qualification, histories, electrical
controls or the existing observational accounting/AC contract. Activation and
natural scheduled observations remain separate gates; see
`docs/operations/current-forecast-analytics-v5.md` and the repair workspace's
Task4 report for verified deployment status rather than inferring it from source.

### Deployed analytics reconciliation (2026-10-29)

The staged current-product adapter described above has since been deployed and
verified with the compatible Earthship UI. Its selected reader source and bounded
acquisition service/timer are now reconciled for publication to remote main; see
`docs/operations/deployed-analytics-reconciliation-20261029.md`. Current health
and independent daily-source quality remain separate. This source publication
does not change the running electrical system or activate new controls.
