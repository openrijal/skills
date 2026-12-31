# Source

- **Upstream repository:** `emilkowalski/skills` (`https://github.com/emilkowalski/skills`)
- **Upstream path:** `skills/gestures`
- **Pinned commit SHA:** `3ee2f065beba5b627beba0217d79d17b9c2a8423`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped

None.

## Local changes

- `SKILL.md`:
  - Replaced 22 em dashes across 18 lines with plain punctuation to comply with `tests/test_repo.py` (`test_no_em_dashes_in_prose`) and formatted `description:` as a YAML folded scalar (`>-`) so YAML parsers handle colons cleanly.
  - Replaced the relative link to unvendored `../pick-ui-library/SKILL.md` with general guidance to prefer accessible component primitives with built-in focus management and dismiss semantics.
