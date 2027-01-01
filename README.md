# Earthship Off-Grid Energy System

Canonical engineering knowledge base for the installed electrical system,
its telemetry, operating boundaries, completed projects, and long-term plan.

The [Earthship physical reference](https://github.com/santyr/earthship) connects this electrical inventory with [passive solar heating](https://github.com/santyr/earthship/blob/main/energy/passive-solar.md), water and household demand. Electrical measurement boundaries remain here.

Start with [the current-system document](docs/architecture/current-system.md).
Historical AGM material is deliberately separated from current lithium
operations.

| Layer | Current implementation |
|---|---|
| Battery | 4 × Discover AES Rackmount 48-48-5120-H |
| BMS gateway | Discover LYNK II |
| Inverter | Schneider XW Pro 6848 |
| MPPT | Schneider MPPT 60-150 |
| DC distribution | Victron Lynx Power In **M8** (installed). Discover 950-0049 planned |
| Automation | OpenHAB |
| Data | PostgreSQL |
| AI manager | Codex |
| Durable memory | Hexmem |
| Operator UI | earthship-ui |
| Mining / discretionary-load policy | None active |

## Planned battery expansion

The generator has no house connection. Allow zero generator support for
household loads or battery recovery. The [five-module expansion plan](docs/operations/five-module-expansion.md)
targets 25.60 kWh and a Discover 950-0049 combiner. Continue to use the
installed 20.48 kWh for live estimates until commissioning.

## Shared solar forecast for HOME

The [master goal](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/Earthship-Solar-Thermal-PV-and-Shades-Master-Goal.md)
and [HOME agent prompt](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/HOME-Earthship-Solar-Agent-Prompt.txt)
live in `earthship-ui`. The plan uses one WeatherNext sunlight forecast for
the 57.4° PV array and the 64.5° glazing. Solar_PV defines the electrical
measurements used to check generation, battery recovery and curtailment.

See the [forecasting plan and validation checks](docs/operations/pv-forecasting.md#shared-weathernext-plan)
before comparing an issued forecast with meter data.

## Canonical documents

- [Current system](docs/architecture/current-system.md)
- [Lynx Power In M8 fuse-conversion record](docs/operations/lynx-power-in-m8-mega-fuse-conversion.md) — prior proposal and unresolved protection checks
- [Energy data architecture](docs/architecture/energy-data-architecture.md)
- [Codex energy management](docs/architecture/codex-energy-management.md)
- [Cross-repository contracts](docs/architecture/cross-repo-contracts.md)
- [Long-term roadmap](docs/architecture/long-term-system-roadmap.md)
- [Operations index](docs/operations/README.md)
- [PV forecasting and array geometry](docs/operations/pv-forecasting.md)
- [Completed projects](docs/projects/completed/README.md)
- [AGM history](docs/history/agm/README.md)
- [Stage 1 reorganization report](docs/audit/stage1-reorganization-report.md)

## Historical AGM dashboard

The retired bank's [battery dashboard](docs/history/agm/battery-dashboard.html)
is archived with the AGM evidence. The obsolete GitHub Pages site was
unpublished on 2026-08-20.

## Safety

The Discover BMS and Schneider protection functions are the electrical safety
authority. OpenHAB provides bounded deterministic automation. Codex, Hexmem,
PostgreSQL, and the UI must never become the sole safety layer or authorize
unreviewed physical actions.

## License

Original project material is licensed under the [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE), identifier `LicenseRef-MITNC-1.0`. Third-party material remains subject to its original license and attribution notices. This change does not revoke permissions granted for previously released versions.
