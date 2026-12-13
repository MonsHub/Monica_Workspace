#!/usr/bin/env python3
"""Draft release notes from an Aha! release export and a Jira fix-version export.

Usage:
  python generate.py AHA_JSON JIRA_JSON [-o OUTPUT]

Read-only: reads the two JSON files and writes one Markdown draft.
Nothing is sent to Aha!, Jira or anywhere else.
"""
import argparse
import json
from pathlib import Path

SECTIONS = ["New", "Improved", "Fixed", "Known issues"]


def classify(issue):
    """Return the section for an issue, or None if it is left out of the notes."""
    labels = issue.get("labels", [])
    if "internal" in labels:
        return None
    if "known-issue" in labels:
        return "Known issues"
    if "fixed-issue" in labels:
        return "Fixed"
    if issue.get("type") == "Bug":
        return "Fixed" if issue.get("status") == "Done" else "Known issues"
    if issue.get("status") != "Done":
        return None
    return "Improved" if "enhancement" in labels else "New"


def build(aha, jira):
    release = aha["release"]
    features = {f["ref"]: f for f in aha.get("features", [])}
    sections = {name: [] for name in SECTIONS}
    gaps = []
    excluded = []
    linked_refs = set()

    for issue in jira:
        key = issue["key"]
        if issue.get("aha_ref"):
            linked_refs.add(issue["aha_ref"])

        section = classify(issue)
        if section is None:
            if "internal" in issue.get("labels", []):
                excluded.append(key)
            else:
                gaps.append(
                    f"{key} is '{issue.get('status')}' and not in the notes. "
                    "Confirm whether it ships in this release."
                )
            continue

        refs = [f"Jira {key}"]
        if issue.get("aha_ref") in features:
            refs.append(f"Aha! {issue['aha_ref']}")
        else:
            gaps.append(f"{key} has no Aha! feature linked. Confirm the reference or mark it as not needed.")

        text = issue.get("customer_summary")
        if not text:
            text = issue["summary"]
            gaps.append(f"{key} has no customer-facing wording. The draft uses the Jira summary; rewrite it.")

        sections[section].append(f"- {text} ({'; '.join(refs)})")

    for ref, feature in features.items():
        if ref not in linked_refs:
            gaps.append(f"Aha! {ref} ({feature['name']}) has no Jira issue in this fix version. Is it shipping?")

    if not release.get("release_date"):
        gaps.append("No release date in the Aha! export.")
    if excluded:
        gaps.append(f"Excluded as internal-only: {', '.join(excluded)}.")

    lines = [
        f"# {release['name']} release notes (draft)",
        "",
        f"Release date: {release.get('release_date') or 'TBD'}  ",
        f"Sources: Aha! {release['ref']}, Jira fix version export",
        "",
    ]
    for name in SECTIONS:
        lines += [f"## {name}", ""]
        lines += sections[name] or ["_No items._"]
        lines.append("")

    lines += ["## Gaps and questions for the writer", ""]
    lines += [f"- [ ] {g}" for g in gaps] or ["- None"]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("aha_json", type=Path, help="Aha! release export (JSON)")
    parser.add_argument("jira_json", type=Path, help="Jira fix-version export (JSON)")
    parser.add_argument("-o", "--output", type=Path, default=Path("docs/release-notes-draft.md"))
    args = parser.parse_args()

    aha = json.loads(args.aha_json.read_text(encoding="utf-8"))
    jira = json.loads(args.jira_json.read_text(encoding="utf-8"))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(build(aha, jira), encoding="utf-8")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
