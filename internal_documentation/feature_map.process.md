# Feature Map Process

STARTER_CHARACTER = 🗺️

Output: `docs/reference/feature_map.md`

## Rules

- Write from the user's point of view: what they can do, not how it is built.
- Stay high level. One row per feature.
- Skip `approval_utilities`, unless users reach the feature through ApprovalTests docs (such as `MarkdownTable` and `SimpleLogger`).
- Use plain English.

## Steps

1. Read the public API: `approvaltests/__init__.py`, `approvals.py`, `combination_approvals.py`, and the `reporters`, `scrubbers`, `namer`, `inline`, `utilities`, and `integrations` folders.
1. Read `docs/README.md` and the pages it links to.
1. List every feature.
1. Put each feature in one of two sections:
   - **Generic**: the feature exists in other ApprovalTests languages.
   - **Python**: the feature only makes sense in Python.
   - If a feature is generic but Python does it in its own way, list the idea under Generic and the Python way under Python.
1. Write each section as a table with the columns `Area | Feature | Python`.
   - **Feature**: a short name that works for any language.
   - **Python**: the function or class name in backticks, or ✅ if there is no single name.
   - Link to the doc page in the Python cell when one exists.
1. Group rows by Area.
1. Check that every name in the table exists in the code.
1. Check that every link works.
1. Ask the user about any feature you are unsure how to place.
