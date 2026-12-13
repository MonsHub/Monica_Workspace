# Release Notes: SafeVault 1.0.0

**Product Name:** SafeVault
**Release Version:** 1.0.0 (initial release)

## Release Summary

SafeVault 1.0.0 is the first release. SafeVault is a data protection application for backup and restore. It includes:

- Scheduled and on-demand backups of files, databases and virtual machines.
- Full, incremental and differential backup types.
- Point-in-time restore, including restore to an alternate location.
- Backup encryption (AES-256) and retention policies.
- Backup job history and email alerts.

Supported deployments: Windows Server 2019 and 2022 (on-premises), Linux (Ubuntu 22.04 and RHEL 9, on-premises), and SafeVault Cloud (SaaS).

## Known Issues

- **Restore to a long path fails on Windows.** Restores to an alternate location fail with `RST-4012` when the path is over 260 characters. Workaround: restore to a folder near the drive root, such as `D:\Restore`.
  **Affects:** Windows Server 2019 and 2022 (on-premises)
  **Reference:** Jira KAN-29
- **Incremental virtual machine backups run as full backups after a snapshot is deleted.** Deleting a virtual machine snapshot outside SafeVault forces a full backup on the next run, which takes longer and uses more storage. Workaround: do not delete snapshots whose names begin with `SV_`.
  **Affects:** Windows Server 2019 and 2022, and Linux (on-premises)
  **Reference:** Jira KAN-30
- **Email alerts for failed backups can be delayed.** Alerts are sent in batches every 15 minutes, so failures may be reported late. Check the job history on the Dashboard, or use webhook notifications for immediate alerts.
  **Affects:** All deployments
  **Reference:** Jira KAN-31

## Fixed Issues

- **Scheduled backups are no longer skipped after a daylight saving time change.** Scheduled backups set for a local time that did not exist, such as 02:30 on the day clocks move forward, now run at the next valid time.
  **Reference:** Jira KAN-32
- **Point-in-time restore returns the correct file version.** Files changed during a backup no longer restore as a mix of old and new content. Back up these files again if they were backed up before this fix.
  **Reference:** Jira KAN-33
- **Encrypted backups can be restored after a key rotation.** Restores of backups made with an earlier encryption key no longer fail with `KEY-2207`.
  **Reference:** Jira KAN-34
