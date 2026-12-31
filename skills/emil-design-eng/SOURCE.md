# Source

- **Upstream repository:** `emilkowalski/skills` (`https://github.com/emilkowalski/skills`)
- **Upstream path:** `skills/emil-design-eng`
- **Pinned commit SHA:** `3ee2f065beba5b627beba0217d79d17b9c2a8423`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped

None. (`SKILL.md`, `TECHNIQUES.md`, and `RECIPES.md` are all vendored.)

## Local changes

- `SKILL.md`:
  - Added a cross-link to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md) for shared visual and motion technique names (line 18).
  - Replaced the relative link to unvendored `../pick-ui-library/SKILL.md` with general guidance to prefer established accessible component libraries such as Base UI or Radix (line 79).
  - Neutralized the external curve-lookup instruction (`easing.dev` / `easings.co`, line 115) so the skill directs reusing existing codebase easing tokens or the table curves instead of fetching remote sites.
- `RECIPES.md`: replaced 17 em dashes across 17 lines with plain punctuation to comply with `tests/test_repo.py` (`test_no_em_dashes_in_prose`).
- `TECHNIQUES.md`: unchanged from upstream.
