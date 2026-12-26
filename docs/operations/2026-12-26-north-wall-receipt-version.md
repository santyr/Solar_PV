# North-wall daily coverage and receipt versions

The daily aggregate reads the original persisted temperature receipts. Its
previous policy selected the version 1 reader after HOME had begun storing
version 2 receipts. On December 25 the legacy selector reported zero
coverage despite 169 numeric Item rows. The numeric Item count alone
cannot establish the age of a reading.

The final switch and BMS auxiliary drop-in now selects the receiver's
version 2 policy for future daily assessments. Keep both earlier drop-ins
for rollback. The selected policy must identify WH31E 193 and declare
the north-wall sensor epoch. Version 1 policy files still select the
version 1 reader for historical replay. A missing or different phase never
triggers a second attempt against another reader. Both paths keep the
source clock, original validity, half-open local dates and receipt digest.
During a phase change, assess each historical window under its applicable
policy. Do not interpret data from a different phase as fresh.

A read-only comparison on December 25 history matched the stored input
digest and found 85,970.630439 valid seconds out of 86,400 using the
configured version 2 epoch. The remaining 429.369561 seconds were a real
coverage gap. This is a replay. The original daily record remains intact.
The three room-device quality flags have separate evidence requirements.

For installation, preserve the current module and effective service
drop-in and compare their hashes before replacement. Install the module
before switching the policy, reload the user manager and check the
effective command, inactive oneshot and waiting timer. Verify the next
natural aggregate through the selected snapshot, including its policy,
phase, coverage and gaps. No historical backfill or equipment command is
needed. For rollback restore the saved drop-in and module after checking
the installed hashes, reload the user manager and verify the original
command and timer. The old reader will again reject version 2 receipts.
