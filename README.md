# Earthship Off-Grid Energy System

Canonical engineering knowledge base for the installed electrical system,
its telemetry, operating boundaries, completed projects, and long-term plan.

Start with [the current-system document](docs/architecture/current-system.md).
Historical AGM material is deliberately separated from current lithium
operations.

| Layer | Current implementation |
|---|---|
| Battery | 4 × Discover AES Rackmount 48-48-5120 |
| BMS gateway | Discover LYNK II |
| Inverter | Schneider XW Pro 6848 |
| MPPT | Schneider MPPT 60-150 |
| DC distribution | Victron Lynx Power In **M8**; four MEGA-fuse branch modification **in progress**, not commissioned |
| Automation | OpenHAB |
| Data | PostgreSQL |
| AI manager | Codex |
| Durable memory | Hexmem |
| Operator UI | earthship-ui |
| Mining / discretionary-load policy | None active |

## Canonical documents

- [Current system](docs/architecture/current-system.md)
- [Lynx Power In M8 fuse-conversion record](docs/operations/lynx-power-in-m8-mega-fuse-conversion.md) — operator project, under-$8 fastener budget, outstanding fault-current checks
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
