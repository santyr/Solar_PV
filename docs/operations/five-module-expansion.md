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

## Before ordering

1. **Module match.** Request one heated 48-48-5120-H (900-0067). Have Discover or
   its authorized supplier check existing serials, build dates, firmware,
   health and proposed new stock for parallel expansion and warranty
   coverage. Keep identifiers private. Obtain a matching and balancing
   procedure. The manual's same-age replacement note supplies no numeric
   EFC cutoff for expansion. Start this check now.
2. **Combiner.** Specify 950-0049 with breakers. Exclude the NB variant.
   Confirm six factory 3 AWG cable pairs, six 100 A fast branch fuses
   (20 kAIC), and two 250 A breaker poles (65 VDC, 25 kAIC) against the
   delivered revision. Five branches use the standard kit. No expansion kit
   or extra 950-0074 pair is budgeted. Have the installer follow manual
   §7.3 for removal of the unused sixth pair before mounting. Retain the
   removed parts and existing M8 sets separately.
3. **Fit.** Verify space and load rating for the added module and 2U
   combiner, suitable rack support, clearances, cable bend radius, strain
   relief and actual factory cable reach to every module. Existing 2 m
   M8 cable reach does not demonstrate fit. Resolve layout before ordering.
4. **Installed quote.** Include freight, mounting supports, grounding,
   network cable, power-conversion conductors and lugs, output fuses and holders,
   permits, any specialist support, commissioning and outage provisions. Obtain
   the complete cost before committing funds.

## Electrical design review

Have a qualified installer document an as-built survey and proposed
one-line diagram. Replace the Lynx battery-branch function with the
combiner. Determine whether any downstream distribution is needed for the
Schneider XW Pro 6848, MPPT 60-150 and other DC equipment. Trace all
existing feeds, disconnects, overcurrent devices, grounding and sensing.
The [four-branch MEGA proposal](lynx-power-in-m8-mega-fuse-conversion.md)
is superseded for expansion. Verify present protection independently.

Check available fault current, DC interrupt ratings, coordination,
conductor ampacity, terminal compatibility and equipment-specific
protection. Verify each breaker pole's permitted use. Do not assign
500 A to a single circuit or assume a 250 A breaker protects the MPPT
branch. Confirm the manufacturer's LYNK network arrangement, shutdown
behavior and Schneider closed-loop limits. Retain existing protection
until the replacement design has been reviewed.

## Outage and acceptance

- Schedule for a favorable solar window with adequate reserve. List
  essential loads and tolerable outages. Provide separately validated
  temporary power where needed or defer the cutover. Preserve local
  configuration backups and a documented safe restoration plan accessible
  with HOME offline. No generator transfer path is assumed.
- Have the installer follow the current manuals for isolation, module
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
