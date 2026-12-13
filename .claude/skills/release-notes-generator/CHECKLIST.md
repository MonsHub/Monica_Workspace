# Release notes structure checklist

Use this list to check a draft before review. Each item is pass or fail.

## Header

- [ ] Starts with a level-1 heading: `# Release Notes: <product> <version>`.
- [ ] Has a `**Product Name:**` line that matches the product name in the release record.
- [ ] Has a `**Release Version:**` line that matches the version in the release record.

## Release Summary

- [ ] Has a `## Release Summary` heading.
- [ ] Summarises the release in two to five sentences or bullets.
- [ ] Lists the supported deployments if the release record names them.
- [ ] Does not list internal-only items.

## Known Issues

- [ ] Has a `## Known Issues` heading, even if there are none. If none, write "None in this release."
- [ ] Each entry names the problem, the affected deployments and the workaround (if any).
- [ ] Each entry has a Jira or Aha! reference.

## Fixed Issues

- [ ] Has a `## Fixed Issues` heading, even if there are none. If none, write "None in this release."
- [ ] Each entry says what changed for the customer.
- [ ] Each entry has a Jira or Aha! reference.
- [ ] Any required customer action is stated.

## Sections

- [ ] Sections appear in this order: Header, Release Summary, Known Issues, Fixed Issues.
- [ ] No section is missing.
- [ ] No extra top-level sections, unless the team has agreed to them.
