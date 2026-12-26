# Living Office historical source boundary

HOME retired the Philips Zigbee room sensor on December 5, 2026. The
retirement verification retained the history of all three openHAB Items
and confirmed their removal. The December 26 inventory returned HTTP 404
for the three Item names. The existing daily quality reader still found
their PostgreSQL tables and included these missing signals in the
December 25 aggregate.

The December 5 local date retains the previous daily assessment because
it includes part of the device's service period. For Denver dates from
December 6 onward the daily job omits these three optional mappings from
its source-quality set before querying observation statistics.

| Canonical source | Retired Item |
| --- | --- |
| thermal.indoor_illuminance | LivingOffice_Shade_Illuminance |
| thermal.room_occupancy | LivingOffice_Shade_Occupancy |
| thermal.room_temperature_c | LivingOffice_Shade_Temperature |

A replacement Item or a required source remains subject to ordinary
checks. A missing occupancy measurement never establishes an empty room.
No missing reading is filled. No weather, battery, power or north-wall
quality requirement changes. Existing daily revisions and the partial
retirement day remain available for as-issued review. No backfill is
required for the forward change.

For verification, compare the aggregate dry run to the selected revision
on the same closed day. Account for the separate change in north-wall
receipt version. Confirm every other retained quality and row count
agrees, then verify the next scheduled snapshot and UI report. To roll
back this change alone, restore the saved daily.py after checking the
installed digest while the daily job is idle. The next run will again
evaluate the retired mappings if their historical tables still exist.
