# Project Charter: Release Notes Generator

**Track:** Documentation capstone
**Idea:** Use Claude to generate release notes from Jira and Aha! records.

## Problem statement

Writers rebuild release notes by hand from Aha! and Jira every release. The work is slow and repetitive, and it is error-prone when scope or dates change late in the cycle.

## Target users

- **Technical writers:** draft, edit and publish release notes.
- **Product managers:** review and approve wording.
- **Support and release managers:** read the notes.

## Input sources

- **Aha! release:** release, epics, features and requirements.
- **Jira:** tickets for the fix version (stories and bugs).
- **Reference:** release note template and style guide.

## Expected output

- Draft notes grouped into **New**, **Improved**, **Fixed** and **Known issues**.
- Customer-language entries, each with Aha! and Jira references.
- A list of gaps and questions for the writer.

## Scope and exclusions

**In scope**

- One product and one release at a time.
- Read-only access to Aha! and Jira.
- Drafts for review.

**Out of scope**

- Publishing without approval.
- Editing Aha! or Jira records.
- Translation.
- Internal-only items.

## Success criteria

1. Every entry traces to an Aha! or Jira record.
2. Writer edit time is down 70% against the last release.
3. Product manager approves in 1 review round.
4. Used on 3 releases in a row.
