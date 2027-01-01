# Charging module five with the Conext MPPT 60-150

**Engineering review · 2027-01-01 · Conditional, not commissioned.** Use
with the [owner checklist](five-module-installation.md#initial-charge).
The goal is to charge one heated 48-48-5120-H independently during a
planned house outage. No generator or Chargeverter is available for this
task. Keep controls unchanged until the preflight checks pass.

## Decision

The MPPT can deliver up to 60 A at 48 V. The module's published continuous
charge rating at 25 °C is 70 A. This establishes current headroom only.
Discover recommends two rack modules for a running XW Pro 6848 NA.
Here the inverter/charger is electrically isolated from the charging circuit.
The other four modules stay isolated from module five and retain their charge.
Never transfer a live bus between the groups or parallel them to equalize.

**Open issue:** Schneider identifies the XW as the normal Xanbus power
source. The MPPT cannot power the network. Neither a lit InsightHome nor
a powered LYNK II proves that Xanbus has power or that the MPPT is following
the BMS. The reviewed manuals do not demonstrate this exact one-module,
XW-isolated combination on the installed firmware.

## Before scheduling an outage

- [ ] Record the installed MPPT, XW, InsightHome, LYNK II and battery
      firmware and export the four-module configuration. Confirm the active
      protocol is **Schneider Electric – Xanbus**. The [deployment record](../projects/completed/lynk2-deployment.md)
      describes direct Xanbus. If the site now uses LV BMS or another
      protocol, stop and obtain the matching procedure.
- [ ] Obtain confirmation from Discover and Schneider for these revisions.
      Can the 60-150 follow charge limits from a single AES module via
      LYNK II with the XW electrically isolated? Which approved Xanbus
      supply, topology, termination and indications prove current and voltage
      control? Does the local charge-rate cap remain effective? Confirm
      the safe way to stop charging on loss of communication. Record the
      answers privately. Do not improvise network power or enable open loop.
- [ ] Have qualified electrical personnel verify a one-line diagram showing
      the protected MPPT-to-module circuit, disconnects, fuses, grounding,
      PV input, isolation of the XW, all other loads and charge sources,
      and the four-module bank. Verify both DC paths and any shared returns
      or backfeeds. The combiner output breakers do not select individual
      batteries. A module breaker alone does not turn off its BMS.
- [ ] Confirm independent power for Xanbus, InsightHome, local network,
      monitoring and essential loads throughout the outage. Use an offline
      copy of the approved switching and rollback instructions. Plan a
      daylight cutoff for restoring four-module operation if solar falls.
      If these checks cannot be met, use a compatible independent charger
      or arrange a bench charge. Do not buy cables for an unverified circuit.

## Temporary InsightLocal settings

Under **Devices → MPPT Charge Controller → Configuration (Advanced)**,
save original values and screenshots. Only use these targets in the approved
charge-only state, with PV isolated and charging inhibited. Read back after
Apply and after any restart. Stop on discrepancies or settings that propagate
unexpectedly. Leave other settings unchanged.

| Setting | Temporary target or check | Status |
|---|---|---|
| Battery Settings → Battery Type / Nominal Battery Voltage | Custom / 48 V | Discover Xanbus guide |
| Battery Capacity | 100 Ah for module five alone | Verify one module on both DC and data networks |
| Battery Temperature Coefficient | 0 mV/°C | Confirm actual BMS cell temperature and no sensor conflict |
| Charger Settings → Charge Mode / Charge Cycle | Primary / 3 Stage | Discover Xanbus guidance, subject to XW-off confirmation |
| Default Battery Temperature | Warm | Default only. Require live temperature data |
| Absorption Time | 180 min where editable | Xanbus recommendation, not a timer proving full charge |
| Maximum Charge Rate | 50% of 60 A = 30 A | Proposed conservative ceiling, not a factory requirement. Lower BMS limits always govern |
| Equalize Support / Equalize Now | Disabled or unavailable | Never equalize lithium |
| Voltage targets | Verify live BMS control | Do not force static voltages, offsets or a fallback profile |
| LYNK II | Only module five, 100 Ah, fresh temperature, SOC, voltage, current, charge permission and limits | No old-bank aggregate or stale data |
| XW Pro | Isolated, no inversion or charging | No temporary XW capacity change. Leave BMS Setup and protections alone |

The [battery manual](#sources) gives 55.2 V bulk/absorption, 53.6 V float
and 2.5 A termination for one module as reference values. Do not override
the BMS with them. The published cell charging range is 4–52 °C. A cold
heated module can consume power before accepting charge. Never override
a cold inhibit. If the incoming SOC happens to be 63%, the nominal deficit
is 37 Ah or 1.89 kWh. At 30 A the ideal constant-current time is 74 minutes.
Allow extra time for variable PV, heat, taper, balancing and restoration.
The 2026 arrival SOC is not a prediction.

## Attended checks and exit conditions

These are verification points for qualified personnel. The device order
below is specific to the controller. It cannot identify the house breakers
or substitute for the site isolation and lockout procedure.

1. Charge all four installed modules fully in their normal configuration.
   Record individual SOC and faults. Stop discretionary demand. Preserve
   enough daylight for the entire outage and rollback.
2. Stop MPPT charging using standby and verify zero charge current. Schneider
   specifies opening the PV disconnect before opening the controller battery
   breaker. Isolate all other sources under the site procedure. Before work
   on connected circuits, wait at least four minutes after all MPPT sources
   are disconnected, honor any longer device wait, and prove absence of
   voltage. Illuminated array conductors can remain live. Never remove a
   battery under active charge or load.
3. Establish the reviewed single-module configuration only while isolated.
   Confirm correct polarity, protection, network termination and covers.
   For controller startup Schneider specifies battery power first. Keep PV
   isolated while verifying one-module BMS identity, temporary settings,
   charge permission and independently powered communications. Verify the
   MPPT sees fresh, valid requests from module five. If this cannot be
   demonstrated, leave PV isolated and restore the original system.
4. Only after all checks pass, enable PV under the approved sequence.
   Compare changing battery current and voltage with MPPT readbacks and
   live BMS requests. Attend continuously. On stale data, temperature
   inhibit, loss of control, unexpected current, fault or insufficient
   daylight, stop charging with the reviewed shutdown procedure. The MPPT
   can retain its last state without a visible alarm. Do not depend on the
   BMS tripping, automatic restart or an assumed zero-current fallback.
5. Verify the module BMS reports 100% and normal charge completion without
   faults. A float indication or elapsed time alone is insufficient. Repeat
   the controlled shutdown and isolation before reconfiguration. Record
   all five individual voltages under comparable unloaded conditions.
   Require every module full and highest minus lowest ≤50 mV. If either
   condition fails, keep groups separate and reassess. The pre-charge
   feature does not replace the §9.7 full-charge instruction.
6. Return to the [final installation checks](five-module-installation.md#final-checks-and-outage)
   only after matching. Restore the full network, correct termination and
   normal Xanbus power arrangement without competing supplies. Verify
   five recognized modules, XW BMS capacity 500 Ah, MPPT capacity 500 Ah,
   normal approved charge rate and healthy control before enabling service.
   For an abort, restore the original four-module wiring and network under
   isolation, verify 400 Ah on both devices and the saved settings, and
   leave the fifth isolated. Do not carry the temporary 100 Ah value into
   either operating configuration. Log the outage separately from normal
   energy data.

## Sources

- [Schneider Conext MPPT 60 installation guide, manufacturer manual hosted by SolarTown](https://solartown.com/content/Conext-MPPT-60-Solar-Charge-Controller-Installation-Guide990-9546.pdf) — disconnect precautions, Xanbus power, startup and shutdown, specifications.
- [Schneider FA333648](https://www.se.com/us/en/faqs/FA333648/) — controller rate calculation.
- [Discover 805-0043](https://discoverenergysys.com/s4x_files/resources/des-aes-rackmount-user-manual.pdf) — Tables 3-1 and 3-3, §§6, 9.7 and 10.
- [Discover minimum bank for Schneider](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/minimum-battery-system-capacity-3) — XW Pro 6848 NA.
- [Direct Xanbus communication failure](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/enabling-lynk-ii-to-communicate-with-schneider-electric-devices-2).
- [Direct Xanbus MPPT settings](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/mppt-solar-charge-controller-configuration) and [XW settings](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/xw-xw-pro-inverter-configuration).
