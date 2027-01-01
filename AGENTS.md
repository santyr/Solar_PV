# Repository Instructions

## Current truths

- The installed bank is four Discover AES Rackmount 48-48-5120-H modules in
  parallel: 400 Ah and 20.48 kWh nominal.
- The generator has no house connection. Assume zero generator backup or
  charging. The [fifth module and 950-0049](docs/operations/five-module-expansion.md)
  are planned only. Keep live capacity tied to the verified hardware epoch.
- Discover LYNK II provides closed-loop Xanbus integration to a Schneider XW
  Pro 6848, MPPT 60-150, and InsightHome/InsightLocal.
- The PV array is 12 Qcells 350 W modules (4.2 kW DC), installed with the XW
  Pro and MPPT on 2021-08-06. Exact module model and string topology are not
  yet documented.
- OpenHAB owns live integration and bounded deterministic automation.
- PostgreSQL owns quantitative history.
- Codex is the supervisory analysis and engineering agent.
- Hexmem owns durable semantic conclusions, not telemetry or authorization.
- earthship-ui owns household forecasting, operator presentation and bounded requests.
- Avalon/Bitaxe mining is dormant and has no active energy-policy role.

## Shared solar forecasting on HOME

Start with the [HOME agent prompt](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/HOME-Earthship-Solar-Agent-Prompt.txt)
and the [master goal](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/Earthship-Solar-Thermal-PV-and-Shades-Master-Goal.md)
in `santyr/earthship-ui`. Use its section 9 for implementation and progress.
Keep the shared WeatherNext sunlight calculation in that repository. Both PV
and passive heating consume the same forecast. Do not start a second model,
provider fetch or scheduler in Solar_PV.

Here, verify the [electrical measurement boundaries](docs/operations/pv-forecasting.md)
and [cross-repository contract](docs/architecture/cross-repo-contracts.md#shared-solar-forecast-plan).
Keep proposed behavior separate from verified deployment and live outcomes.

## Source-of-truth order

1. BMS/inverter/protection hardware for electrical safety.
2. Live OpenHAB, PostgreSQL, systemd, and deployed source for current state.
3. Current canonical documents under `docs/architecture/` and
   `docs/operations/`.
4. Verified Hexmem records with provenance.
5. Completed-project and historical material.

Never promote a plan, memory, UI label, or historical rule above live evidence.

## Before writes

- Retrieve relevant Hexmem context with private sensitivity.
- Inspect repository status and preserve unrelated work.
- Back up mutable production configuration and data.
- Validate the exact target and downstream contracts.
- Keep physical actions, electrical settings, OpenHAB writes, and database
  migrations separately authorized.
- Prefer reversible, test-backed changes with explicit rollback.

## Hexmem

- Recall at the start of substantive work; verify drift-prone facts live.
- Store durable decisions, verified findings, corrections, and outcomes with
  source and confidence after verification.
- Never store credentials, tokens, keys, private dumps, or routine telemetry.
- Memory may inform reasoning but never authorize a side effect.
- Supersede stale records explicitly.

## Historical AGM warning

Files under `docs/history/agm/`, `data/historical/agm/`, the archived
historical dashboard, and related photos describe the retired 830 Ah Fullriver
AGM bank.
Do not apply Peukert corrections, AGM voltage-SOC curves, tail-current rules,
temperature compensation, float/absorption values, or safety-mode settings to
the Discover bank.

## Cross-repository boundary

Read `docs/architecture/cross-repo-contracts.md` before changing an OpenHAB
Item, rule ID, REST path, PostgreSQL contract, scheduler, or UI control.
Preserve Lightning Goats feeder compatibility and treat dormant mining
repositories as history unless a separately approved reactivation occurs.

## Maintenance responsibility

Keep `docs/architecture/current-system.md` and the long-term roadmap current
after verified hardware, firmware, topology, ownership, or lifecycle changes.
Keep forecasts labeled, record evidence gaps, and never rewrite historical
reports to look current.
