# Source

- **Upstream repository:** `emilkowalski/skills` (`https://github.com/emilkowalski/skills`)
- **Upstream path:** `skills/animate-expo`
- **Pinned commit SHA:** `3ee2f065beba5b627beba0217d79d17b9c2a8423`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped

None. (`SKILL.md` and `RECIPES.md` are both vendored.)

## Local changes

- `SKILL.md`:
  - Replaced 47 em dashes across 43 lines with plain punctuation to comply with `tests/test_repo.py` (`test_no_em_dashes_in_prose`) and formatted `description:` as a YAML folded scalar (`>-`) so YAML parsers handle colons cleanly.
  - Replaced `npx expo install` package-installation directives (lines 84 and 210 upstream) with instructions to check `package.json` locally and ask the user before adding dependencies.
  - Added a cross-link from the parallax mention under reduced motion to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#composition-and-depth).
- `RECIPES.md`:
  - Replaced 25 em dashes across 22 lines with plain punctuation.
  - Replaced `npx expo install` setup commands (lines 10, 13, 273 upstream) with a package checklist verified locally in `package.json`.
