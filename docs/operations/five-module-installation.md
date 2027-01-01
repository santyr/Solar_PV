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

## 1. Survey before purchasing parts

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
- [ ] Compare build dates and firmware with Discover. Arrange a compatible
      means of separately charging the incoming module before the outage.
      Do not connect a partly charged module to the bank to equalize it.

## 2. Complete the design before shutdown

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

## 3. Prepare and fit the hardware

- [ ] Inspect equipment on receipt. Confirm exact models, undamaged
      connectors, six factory cable pairs and correct fuses. Follow the
      Discover matching procedure. Battery manual §9.7 calls for full
      charge on each module before paralleling and recommends a voltage
      spread no greater than 50 mV. Record each module's voltage and SOC.
      Stop on a mismatch or BMS fault.
- [ ] With the new combiner isolated and before mounting, follow §7.3 to
      remove the unused sixth cable pair. Retain it. Use the five factory
      pairs. Keep the old 950-0074 M8 sets separate.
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
- [Schneider MPPT 60 150 installation guide](https://solar.se.com/eu/wp-content/uploads/sites/4/2023/03/Conext-MPPT-60-Solar-Charge-Controller-Installation-Guide990-9546.pdf)
