#!/usr/bin/env python3
"""Flag terms in a release notes draft that break the style guide.

Usage:
  python check_terms.py DRAFT.md

Prints one line per finding: line number, the flagged text and the suggested
replacement. Exits with 1 if anything is flagged, 0 if the draft is clean.
Read-only: the draft is not changed.
"""
import re
import sys
from pathlib import Path

# (pattern, suggestion). Patterns are case-insensitive whole-word matches.
RULES = [
    (r"log in", "sign in"),
    (r"log into", "sign in to"),
    (r"click on", "select"),
    (r"click here", "name the destination of the link"),
    (r"see below", "name the section, or link to it"),
    (r"see above", "name the section, or link to it"),
    (r"the (red|green|yellow) ", "name the item without relying on colour"),
    (r"recover", "restore (if this means returning data)"),
    (r"retrieve", "restore (if this means returning data)"),
    (r"utilize", "use"),
    (r"in order to", "to"),
    (r"prior to", "before"),
]

COMPILED = [(re.compile(rf"\b{pattern}\b", re.IGNORECASE), suggestion) for pattern, suggestion in RULES]

# Product name is checked case-sensitively, so the correct "SafeVault" is not flagged.
PRODUCT_NAME = [
    (re.compile(r"\bSafe Vault\b"), "SafeVault"),
    (re.compile(r"\b[Ss]afevault\b"), "SafeVault"),
    (re.compile(r"\bSAFEVAULT\b"), "SafeVault"),
]


def check(text):
    """Return a list of (line_number, flagged_text, suggestion)."""
    findings = []
    for number, line in enumerate(text.splitlines(), start=1):
        for regex, suggestion in COMPILED + PRODUCT_NAME:
            for match in regex.finditer(line):
                if match.group(0) != suggestion:
                    findings.append((number, match.group(0), suggestion))
    return findings


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    path = Path(sys.argv[1])
    findings = check(path.read_text(encoding="utf-8"))
    for number, flagged, suggestion in findings:
        print(f"{path}:{number}: '{flagged}' -> {suggestion}")
    if not findings:
        print(f"{path}: no flagged terms")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
