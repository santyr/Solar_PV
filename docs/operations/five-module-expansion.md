# Five-module expansion and Discover 950-0049

**Decision · 2027-01-01** — Plan one additional Discover AES Rackmount
48-48-5120-H and a breaker-equipped 950-0049 for all five branches. No
purchase, installation or settings change is recorded here. The generator
has no house connection. Model zero generator energy for household loads
and battery charging, including during maintenance.

| Measure | Installed | Planned |
|---|---:|---:|
| Parallel modules | 4 | 5 |
| Capacity at 51.2 V | 400 Ah | 500 Ah |
| Nominal DC energy | 20.48 kWh | 25.60 kWh |
| Nominal DC energy from full to 10% | 18.432 kWh | 23.040 kWh |
| Battery branch distribution | Lynx Power In M8 | Discover 950-0049 |

The additional 4.608 kWh above the operating floor buys time to reach
the next productive solar window. At a sustained net battery draw of
6.5 kWh/day it adds about 17 hours. This illustrative case assumes a full
start and nominal capacity. Use measured battery discharge for site
estimates. Neither household AC runtime nor additional PV is guaranteed.
The same energy deficit takes roughly the same energy to replace. A deeper
draw into the extra reserve requires additional generation.

The owner intends to install the system. Use the [owner installation checklist](five-module-installation.md)
for site measurements, protection review and commissioning. Both manufacturers
specify qualified personnel for electrical work.

## Stage 1 — buy the hardware and check fit

The owner will carry out the installation. Use qualified help for any
work outside the owner's electrical training. Keep the four-module system
in service during preparations. Plan a separate outage for any work that
would disturb live equipment or its supports.

| First order | Quantity | Check before ordering |
|---|---:|---|
| Heated AES 48-48-5120-H (900-0067) | 1 | Confirm build date, firmware, compatibility and warranty for expansion with Discover. Keep serials private. |
| 950-0049 combiner with breakers | 1 | Exclude NB. Verify six fused factory cable pairs, two 250 A poles and mounting hardware. |
| 950-0050 Quick Stack bracket sets | 2 | One per new unit. Confirm combiner fit and deduct any bundled sets. |

Evaluate the [MPPT-only charging option](mppt-fifth-module.md) before
buying a charger. It requires a planned outage, a verified independent
Xanbus supply and live control with the XW isolated. If any condition
is unresolved, use the [independent charger option](five-module-installation.md#initial-charge).
Neither option places the house on module five alone. Defer custom cables, lugs and feeder protection purchases
until the layout and electrical design are checked.

The [battery box record](../projects/completed/discover-battery-upgrade.md)
gives 48 × 36 × 24 inches. A nominal three-level stack at 7.05 inches per
level leaves about 2.85 inches overhead. Check the actual lid, side spacing,
rear bends, support and anchoring. Allow at least 1.75 inches above and on
both sides per Quick Stack §6. Check the two stacks separately.

The preferred trial layout adds module five above the left pair and the
combiner above the right pair. **Top placement is a fit check only.** Discover
805-0056 §6.2 specifies middle placement. Obtain Discover confirmation
for a split layout and any top mounting. If top mounting is unsupported,
evaluate the middle of the right stack with a module above and below.
If neither split arrangement is supported, redesign before proceeding.
Check every factory lead to its actual connector, especially bottom left.
Do not move energized stacks or leave unsecured hardware on the live bank.

## Stage 2 — measure, review protection, then order feeders

Keep the Lynx Power In M8 as the proposed downstream bus so the existing
4/0 inverter cables can stay in place. All five battery branches go to
the combiner. No direct battery branch remains on the Lynx. Trace the
XW, MPPT, shunts, returns, grounds and other feeds on the as-built diagram.
Verify whether the Lynx was modified and whether its terminals and cover
accept the proposed lugs. The [MEGA proposal](lynx-power-in-m8-mega-fuse-conversion.md)
is superseded for expansion.

Use the [measurement checklist](five-module-installation.md#feeder-measurements).
The previous 48-inch positive path and 36-inch negative path were budget
estimates for middle placement. Discard them as order dimensions. Confirm
circuit count and cable gauge before fabricating anything. The combiner
manual calls for balanced loading across its two breaker poles. Do not
bridge the poles or assume a single feeder is approved. Verify the proposed
common bus arrangement with Discover.

Resolve the [existing PDP interrupt-rating uncertainty](../architecture/current-system.md)
for the five-module fault contribution. Verify current limiting, protection
coordination, terminal ratings, cable ampacity and the independent MPPT
protection. Include DC-rated output fuses near the combiner per §7.4.
Branch fuses and the 250 A poles do not resolve these checks. Order the
measured assemblies, holders, fuses, strain relief, ground and communications
parts only after this review. Keep the old cables and a rollback diagram.

## Outage and acceptance

- Schedule for a favorable solar window with adequate reserve. List
  essential loads and tolerable outages. Provide separately validated
  temporary power where needed or defer the cutover. Preserve local
  configuration backups and a documented safe restoration plan accessible
  with HOME offline. No generator transfer path is assumed.
- Follow the current manuals for isolation, module
  matching, unused cables, mounting, protection, torque, networking and
  startup. Require documented inspection and a safe fallback if any check
  fails. No live work or automatic control changes are authorized here.
- Confirm all five modules are recognized, 500 Ah is represented correctly,
  the LYNK II and Schneider devices agree on charge limits, and no faults
  are active. Check current sharing under charge and discharge, temperature,
  cell spread, shutdown and recovery. Record acceptance before relying on
  the added reserve.
- Record the exact transition and outage privately. Start a new verified
  analytics epoch, preserve the four-module history and flag mixed days.
  Reconcile OpenHAB, PostgreSQL, earthship-ui and reserve calculations.
  Update the [current system](../architecture/current-system.md), README
  and AGENTS.md only after verification. Review at first full recharge,
  after one week and after the next low-solar episode. Track minimum margin,
  recovery time and deferred loads by epoch through March.

## Manufacturer references

- [Discover AES Rackmount manual, §9.7](https://discoverenergysys.com/s4x_files/resources/des-aes-rackmount-user-manual.pdf)
- [950-0049 product and downloads](https://discoverenergysys.com/products/lithium-batteries/accessories/battery-module-combiner)
- [Combiner manual 805-0055, §§3, 7.3, 9–10](https://discoverenergysys.com/s4x_files/resources/805-0055-aes-rackmount-battery-module-com.pdf)
- [Combiner data sheet 808-0043](https://discoverenergysys.com/s4x_files/resources/808-0043-aes-rackmount-battery-module-combiner-data-sheet.pdf)
