# Source

- **Upstream repository:** `emilkowalski/skills` (`https://github.com/emilkowalski/skills`)
- **Upstream path:** `skills/choreograph`
- **Pinned commit SHA:** `3ee2f065beba5b627beba0217d79d17b9c2a8423`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped

None. (`SKILL.md` and `RECIPES.md` are both vendored.)

## Local changes

- `SKILL.md`:
  - Replaced 16 em dashes across 11 lines with plain punctuation to comply with `tests/test_repo.py` (`test_no_em_dashes_in_prose`) and formatted `description:` as a YAML folded scalar (`>-`) so YAML parsers handle colons cleanly.
  - Added a cross-link in Step 3 to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#motion-and-physicality) for the canonical definition of **Secondary motion**.
- `RECIPES.md`: unchanged from upstream.
