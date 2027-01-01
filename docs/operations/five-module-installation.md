# Owner installation checklist for five heated AES modules

Use with the [expansion plan](five-module-expansion.md). The owner confirmed
the heated 48-48-5120-H (900-0067) on 2027-01-01. Verify every nameplate
before work. The existing four modules supply the house without a connected
generator. The proposed 950-0049 includes breakers. This checklist does
not cover the NB model.

Discover and Schneider specify qualified personnel. If you lack training
in high-current battery DC, PV isolation, fault protection or testing,
use a qualified electrician for those steps. Resolve permits and inspection
with the local authority. This checklist is for preparation and verification.
The site wiring diagram and source-specific switching sequence are still open.

## 1. Survey and stage the first order

- [ ] Photograph the rack front and rear, accessible cable markings, Lynx,
      XW distribution equipment, MPPT disconnects and protective device
      labels without opening energized covers. Keep photos and serials private.
- [ ] Draw each positive and return path, including shunts, grounding,
      taps, auxiliary loads and each source of backfeed. Mark the protection
      for the XW and the MPPT separately. Confirm whether either uses a
      shared downstream bus. Record DC voltage, interrupt rating, size and
      location of every fuse and breaker. Do not assume the October Lynx
      modification was completed.
- [ ] Check rack support, lifting assistance, added 3U module and 2U
      combiner space, service clearance, connector bend radius and factory
      cable reach. Verify the actual mounting system against §8 of 805-0055.
- [ ] Compare build dates and firmware with Discover. Select the initial
      charge method and confirm power for monitoring before the outage.
      Do not connect a partly charged module to the bank to equalize it.

## 2. Check fit and complete the second order

- [ ] Dry-fit with an unpowered mock-up or isolated hardware in the
      approved position. Check cable routing without placing tools or
      hardware over energized terminals. Verify space for the LYNK II and access to
      all controls, including the lower modules.

- [ ] Check the model labels, connectors, six factory pairs and fuses.
      With the new combiner isolated and before final mounting, remove
      and retain the unused sixth pair per combiner §7.3.

### Feeder measurements

- [ ] Confirm the downstream Lynx layout and pole use first. Trace each
      run with a flexible mock cable of comparable diameter, including
      the internal route to the rear knockout, strain relief, permitted
      bend radius, support and service access. Use drawings or templates
      until the equipment is safely isolated. No live cover removal.
- [ ] Record hole-center to hole-center distances, lug rotation, barrel
      clearance and holder stud sizes. Copy rows for each approved run.
      Check each end against the actual hardware before ordering.

| Run | Ends to verify | Length | Lug orientation |
|---|---|---|---|
| Positive to fuse | 3/8 inch breaker to holder | TBD | TBD |
| Positive from fuse | Holder to Lynx M8 | TBD | TBD |
| Negative return | Combiner M8 to Lynx M8 | TBD | TBD |

### Protection and outage preparation

- [ ] Confirm the combiner's output layout and protective devices on the
      one-line. Section 7.4 of the combiner manual calls for DC fuses on
      positive power conversion cables near the combiner. Include rated
      holders and conductor protection. Neither factory branch fuses nor
      two 250 A poles by themselves establish inverter or MPPT protection.
- [ ] Check the existing 4/0 conductors for reach, ampacity, lug hole size,
      strain relief and terminal approval. The combiner power connections use
      3/8 inch positive breaker studs and M8 negative connections. Do not
      assume existing lugs fit. Resolve grounding and all downstream taps.
- [ ] Write the shutdown, isolation, voltage-test, startup and rollback
      sequence against the actual disconnects and equipment manuals.
      Identify every isolation point and test point. Stop if any path is
      unknown. Arrange independent power for essential loads or plan for
      their outage. Save controller settings and keep manuals offline.

## 3. Prepare the batteries and cut over

### Initial charge

The owner reports that in 2026 the three incoming modules read **63%**
and the single working module was charged to match before all four were
brought online. The [roadmap](../architecture/long-term-system-roadmap.md)
records module four operating alone while cables were pending. Exact
voltage spread, switching order and temporary settings are unverified.
Preserve this as operating history. For this expansion use the full-charge
procedure in Discover 805-0043 §9.7, including its warning on p. 28.

**Choose one path before disturbing the four-module bank.**

- [ ] **Existing MPPT.** Complete the [MPPT-only worksheet](mppt-fifth-module.md).
      Proceed only after its checks pass. This requires an outage. The XW
      cannot run the house from module five during this procedure.
- [ ] **Independent charger.** Keep the original bank and controls in
      service and keep module five off their DC and LYNK networks.
      Arrange a supplier bench charge or borrow/rent a compatible standalone
      charger with the correct protected harness. Verify the exact charger,
      profile, termination, current limit, protective devices and temperature
      limits against 805-0043 §§3 and 10 for **one** heated module. A generic
      48 V label is insufficient. Postpone if neither path is ready.
- [ ] If powering the separate charger from house AC, use surplus daytime
      solar, allow for conversion losses and keep reserve for the house.
      Example at 50% initial SOC, approximately 2.56 kWh must be stored
      before losses or heating. Allow extra time for termination and
      balancing. Verify full charge and no faults on the new module.

**Both paths**

- [ ] Verify each original module is full. For the MPPT path, charge the
      four before isolation and recheck after charging module five. For an
      independent charger, finish the original bank under normal solar
      operation. If a group falls back, keep it separate until fully
      charged. Never join at a shared partial SOC.
- [ ] With charging and loads removed under the approved outage procedure,
      verify all five full and compare individual module voltages under
      equivalent conditions using a suitable calibrated meter and the
      manufacturer's test method. Record highest minus lowest. Use 50 mV
      maximum as the acceptance check. A common bus reading cannot show
      the pre-connection difference. Stop on uncertainty or mismatch.

**Breaker limits.** Module breakers and BMS power buttons are independent.
The two combiner breakers control equipment outputs. Neither provides
charge matching. Do not transfer a running XW/MPPT system between the bank
and a single module, disconnect the last battery under charge or load, or
use parallel current to equalize modules. Discover recommends two AES
modules for the XW Pro 6848 NA. A different Ah setting cannot supply the
missing surge capacity. Loss of the bank during charging risks a voltage
spike. The linked worksheet addresses an isolated, charge-only configuration.

### Final checks and outage

- [ ] Confirm the recorded matching checks still hold immediately before
      paralleling. Keep the old 950-0074 M8 sets separate.
- [ ] For qualified personnel only, isolate and secure all sources under
      the reviewed procedure. Verify absence of voltage at every work point
      with an appropriately rated tester verified before and after use.
      Treat module terminals and illuminated PV conductors as potential
      live sources. A software shutdown or combiner button alone cannot
      establish electrical isolation.
- [ ] Use the combiner manual §§7–10 and the approved diagram for mounting,
      grounding, cable support, protected outputs and module connections.
      Check polarity independently before mating. Check every SurLok latch.
      Restore all covers before energizing. Record each torque with a
      calibrated tool and the applicable manual revision.

| 950-0049 connection only | Torque per 805-0055 §§7.3–7.4 |
|---|---:|
| M6 module cable terminals | 8–10 N·m |
| M8 negative power conversion terminals | 21.4 N·m |
| 3/8 inch positive breaker terminals | 21.4–23.7 N·m |

Check the delivered revision before use. These values do not apply to
Schneider equipment, other fuse holders or the Lynx.

## 4. Commission and record

- [ ] Save the 400 Ah configuration before work. With loads and charging
      inhibited, follow the exact startup instructions for the delivered
      revisions. Quick Stack §7 stages modules 30 seconds apart with a
      fault check at each step. Resolve any ambiguity in breaker versus
      BMS key order with Discover before startup (805-0043 §§6.2 and 9.7).
- [ ] Before enabling normal operation, verify five modules on LYNK II.
      In the installed direct Xanbus configuration, confirm the BMS
      reports **500 Ah** to the XW Pro. Set MPPT Battery Capacity to
      **500 Ah** and restore its reviewed normal charge-rate limit.
      Verify both after Apply. Stop on stale limits or an incorrect count.
      If reverting to four, restore the saved four-module settings and
      verify before resuming. Do not change the software epoch on a test.

- [ ] Confirm the last battery's LYNK connection to the combiner via CAT6
      and the combiner's connection to LYNK II. Verify termination and the
      Schneider Xanbus interface against the gateway instructions.
- [ ] Follow the reviewed startup sequence. Verify five distinct modules,
      500 Ah aggregate capacity, BMS charge/discharge limits, Schneider
      closed-loop status, no faults and correct AC output before restoring
      discretionary loads. Never override a BMS inhibit to complete startup.
- [ ] Check current sharing in both directions, cell spread, connectors
      and temperatures under normal load. Stop on unexplained imbalance,
      abnormal heating or communication loss. Restore service only through
      a verified configuration.
- [ ] Record outage and commissioning timestamps, new configuration and
      baseline readings. Preserve the old analytics epoch. Review the first
      recharge and first overnight low against the new 25.60 kWh nominal bank.

## References to keep offline

- [Discover battery manual, §9.7](https://discoverenergysys.com/s4x_files/resources/des-aes-rackmount-user-manual.pdf)
- [Discover combiner manual 805-0055](https://discoverenergysys.com/s4x_files/resources/805-0055-aes-rackmount-battery-module-com.pdf)
- [Schneider XW Pro NA installation guide](https://solar.se.com/us/wp-content/uploads/sites/7/2021/10/XW-Pro-NA-Installation-Guide_990-91228.pdf)
- [Schneider MPPT 60 150 installation guide](https://solartown.com/content/Conext-MPPT-60-Solar-Charge-Controller-Installation-Guide990-9546.pdf)
- [Quick Stack 805-0056, §§6–7](https://discoverenergysys.com/s4x_files/resources/805-0056-aes-rackmount-quick-stack-rack-manual.pdf)
- [Discover minimum bank for Schneider](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/minimum-battery-system-capacity-3)
- [XW Pro settings](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/xw-xw-pro-inverter-configuration)
- [MPPT settings](https://docs.discoverenergysys.com/805-0033-lynk-ii-installation-manual/release/mppt-solar-charge-controller-configuration)
