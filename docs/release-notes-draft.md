# Example Product 4.2 release notes (draft)

Release date: 2026-12-01  
Sources: Aha! EXP-R-42, Jira fix version export

## New

- You can now schedule CSV exports to run daily or weekly. (Jira EXP-101; Aha! EXP-1)
- SSO for admin role (Jira EXP-103; Aha! EXP-3)

## Improved

- Dashboards load faster for accounts with large data sets. (Jira EXP-102; Aha! EXP-2)

## Fixed

- Fixed an issue where CSV exports with no rows were missing the header row. (Jira EXP-104)

## Known issues

- Scheduled exports may run at the wrong time for some time zones. A fix is in progress. (Jira EXP-105; Aha! EXP-1)

## Gaps and questions for the writer

- [ ] EXP-103 has no customer-facing wording. The draft uses the Jira summary; rewrite it.
- [ ] EXP-104 has no Aha! feature linked. Confirm the reference or mark it as not needed.
- [ ] EXP-107 is 'To Do' and not in the notes. Confirm whether it ships in this release.
- [ ] Aha! EXP-4 (Bulk user import) has no Jira issue in this fix version. Is it shipping?
- [ ] Excluded as internal-only: EXP-106.
