---
name: release-notes-generator
description: Generate release notes in the following structure:
Product Name:
Release Version:

Release Summary
Known Issues
Fixed Issues

Validate technical documentation for style, terminology, structure, and accessibility against the team style guide. Use when the user asks to generate release notes or README.
---

# Release Notes Generator

Copy this checklist and complete each step:
- [ ] Run scripts/check_terms.py on the draft and fix flagged terms
- [ ] Check structure against CHECKLIST.md
- [ ] Check voice and tone against STYLE_GUIDE.md
- [ ] Return findings grouped by severity, each with a suggested rewrite
