# Codex Energy Review Workflows

These workflows are provider-neutral. Codex is the current analyst, but a
future in-house model can use the same CLI, PostgreSQL products, OpenHAB
readbacks, reports, and Hexmem records.

## Session start

1. Recall private Hexmem context for `earthship-energy`, naming the subsystem
   and current task.
2. Read `AGENTS.md`, `docs/architecture/current-system.md`, and the relevant
   operations runbook.
3. Verify drift-prone memory against live OpenHAB, PostgreSQL, systemd, and the
   deployed repository revision.
4. Check timestamps, units, sign conventions, system epoch, and stale status.
5. Separate observation, inference, recommendation, and authorized action.

Memory is evidence, never authorization. Do not expose credentials in command
output and do not place raw telemetry in Hexmem.

## Named reproducible reviews

Run from `/home/sat/Solar_PV/analytics` with `PYTHONPATH=src`:

```bash
python3 -m earthship_energy.cli validate-sources --read-only
python3 -m earthship_energy.cli report monthly --format json
python3 -m earthship_energy.cli report winter --format json
python3 -m earthship_energy.cli report lifecycle --format json
python3 -m earthship_energy.cli report modules --format json
python3 -m earthship_energy.cli simulate \
  --start 2026-07-19 --end 2026-08-20 \
  --reserve-soc-pct 20 --pv-multiplier 1.0 \
  --load-multiplier 1.0 --inverter-efficiency 0.9
```

- **Monthly energy review:** cite the private monthly report path and SHA-256,
  compare PV/load/SOC/recharge metrics with the prior month, and investigate
  only reproducible anomalies.
- **Winter sufficiency review:** require actual November–March rows. Treat
  `insufficient_winter_observations` as the conclusion until they exist.
- **Lifecycle review:** use analytics EFC and recharge completeness rather
  than Schneider's cycle counter alone.
- **Module review:** use the checksum-pinned LYNK batch provenance and report
  current-sharing, cell-spread, temperature, throughput, and fault trends;
  never probe or modify the closed-loop battery network for telemetry.
- **Scenario review:** preserve observed inputs, state assumptions explicitly,
  and compare 100/90/80/70/60% usable SOH plus PV/storage alternatives.
- **Anomaly review:** start from a structured pending event, reproduce its
  detector result, inspect the underlying compact rows and only then inspect
  bounded raw history.

## Winter battery review

Keep the report, household observations, timestamps, snapshot IDs and
digests private. Use the scheduled job's [report variant](scheduled-jobs.md#pending-investigations-and-codex).
For qualified power, reproduce the same half-open America/Denver month with
`report power`, the deployed `--power-evidence-policy`, and explicit
`--start` and `--end` dates. Check the report against the reviewed revisions.
A separate `report winter` result applies only to its own inputs.

1. Count expected local dates in the same battery epoch. Select the latest
   power and AC snapshots independently per date before applying quality
   checks. Verify digests and coverage. Never substitute an older passing
   revision. List missing dates and keep unmatched AC separate.
2. Report median and lowest daily minima, daily maxima, days reaching ≥99%
   and 100%, and the longest consecutive run missing ≥99%. Show the eligible
   denominator. Unknown days interrupt confirmed streaks. Keep PV input,
   controller DC output and inverter AC output separate. Compare energy on
   matched dates without filling gaps or inferring load from DC differences.
3. For each episode measure elapsed time from the end of qualified ≥99%
   coverage to the next qualified return. Also time recovery from the first
   observation of the minimum plateau. Record the first 100% separately.
   Use elapsed instants across clock changes. Check adjacent months for
   boundaries and flag gaps or unresolved endpoints. Daily extrema alone
   cannot establish duration or uninterrupted discharge.
4. Estimate nominal DC margin as bank kWh × (minimum SOC % − operating
   floor %) / 100. Document the floor independently of simulation defaults.
   Conversion losses, temperature, capacity and SOC error limit the estimate.
   It cannot establish hours of AC service.
5. Record which loads were deferred, for how long, whether they resumed and
   how disruptive that was. Distinguish operator reports from metered energy.
   Check independent weather and charging evidence before assigning causes.
   Evaluate [storage options](../architecture/long-term-system-roadmap.md#winter-validation-checkpoint)
   using the observed starting state and a stated essential-load scenario.
   Label assumed demand and available PV explicitly.

## Hexmem capture after verification

Store one atomic semantic record only when the result will matter in a later
session. Include:

- subject and conclusion;
- observation date and system epoch;
- repository revision;
- report, SQL, CLI, or receipt evidence reference;
- verification state and confidence;
- review trigger or expiry condition;
- superseded record relationship where applicable.

Suitable records include a verified winter conclusion, a hardware milestone,
an anomaly root cause, a lifecycle decision, or a corrected system fact.
Routine successful timer runs, raw measurements, credentials, dumps, and
transient investigation notes stay out of Hexmem.

## Session close

1. Re-run the relevant command and regression tests.
2. Verify live readback and protected-control state when production changed.
3. Commit source/runbook evidence and verify the published Git revision.
4. Record durable conclusions in Hexmem with provenance.
5. Leave unresolved structured events pending; never convert uncertainty into
   a confident memory.
