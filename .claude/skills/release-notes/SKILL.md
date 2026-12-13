---
name: release-notes
description: Draft release notes for one product release from an Aha! release export and a Jira fix-version export. Groups entries into New, Improved, Fixed and Known issues, keeps Aha! and Jira references, and lists gaps for the writer. Use when asked to draft, update or check release notes for a release.
---

# Release notes draft

This skill produces a **draft** for review. It never publishes, and it never edits Aha! or Jira.

## Inputs

- `samples/aha_release.json` (or a real Aha! export): `release` (ref, name, release_date) and `features` (ref, name, description, status).
- `samples/jira_fix_version.json` (or a real Jira export): one object per issue with `key`, `type`, `status`, `summary`, optional `customer_summary`, optional `aha_ref`, and `labels`.
- `samples/style_guide.md`: the voice rules for customer-facing text.

## Steps

1. Run the generator to build the deterministic draft:

   ```
   python .claude/skills/release-notes/generate.py samples/aha_release.json samples/jira_fix_version.json -o docs/release-notes-draft.md
   ```

   Sorting rules, in order: an issue labelled `internal` is excluded. An issue labelled `known-issue` goes to Known issues, and one labelled `fixed-issue` goes to Fixed, whatever its status. Otherwise a Bug is Fixed when Done and Known issues otherwise. A Story is New when Done, or Improved when labelled `enhancement`. Other unfinished items go to the gaps list.

2. Open the draft. For every gap that says "no customer-facing wording", rewrite that entry in customer language using `samples/style_guide.md`. Keep the Jira and Aha! references exactly as they are. Do not add features or claims that are not in the sources.

3. Leave the "Gaps and questions for the writer" section for the writer to resolve. Do not delete gaps you have not actually resolved.

4. Report the result to the writer. Say which entries were rewritten and which gaps remain. Do not publish or commit the draft unless the user asks.
