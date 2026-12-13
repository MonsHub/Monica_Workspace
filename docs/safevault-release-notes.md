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

- **Restore to a long path fails on Windows.** Restoring to an alternate location fails with error `RST-4012` when the destination path is longer than 260 characters, and the job ends as Partially completed. Workaround: restore to a folder closer to the drive root, such as `D:\Restore`, then move the files. You can also enable long path support in Windows and restart the SafeVault agent. Affects Windows Server 2019 and 2022 (on-premises).
  **Reference:** Jira KAN-29
- **Incremental virtual machine backups run as full backups after a snapshot is deleted.** If a snapshot is deleted outside SafeVault, the next incremental backup runs as a full backup. It succeeds but takes longer and uses more storage. Workaround: do not delete snapshots that SafeVault created (names begin with `SV_`). Affects Windows Server 2019 and 2022 and Linux (on-premises).
  **Reference:** Jira KAN-30
- **Email alerts for failed backups can be delayed.** Alerts are sent in batches every 15 minutes, so you may not hear about a failed or partially completed backup right away. Check the job history on the Dashboard after critical backups, or configure the webhook notification (Settings > Notifications > Webhook) for immediate alerts. Affects all deployments.
  **Reference:** Jira KAN-31

## Fixed Issues

- **Scheduled backups are no longer skipped after a daylight saving time change.** Scheduled backups set for a local time that did not exist, such as 02:30 on the day clocks move forward, were skipped. Schedules now run at the next valid time, and the job history shows the adjusted start time.
  **Reference:** Jira KAN-32
- **Point-in-time restore returns the correct file version.** Files changed during a backup could restore as a mix of old and new content. The backup engine now reads files from a consistent snapshot and checks each file's checksum on restore. Files backed up before this fix should be backed up again.
  **Reference:** Jira KAN-33
- **Encrypted backups can be restored after a key rotation.** Restores of backups made with a previous encryption key failed with `KEY-2207`. SafeVault now keeps a versioned key store and selects the matching key automatically.
  **Reference:** Jira KAN-34
