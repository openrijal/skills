# Source

- **Upstream repository:** `nextlevelbuilder/ui-ux-pro-max-skill` (`https://github.com/nextlevelbuilder/ui-ux-pro-max-skill`)
- **Upstream path:** `.claude/skills/ui-ux-pro-max`
- **Pinned commit SHA:** `c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped (90 files)

- `scripts/` (50 files: 37 `.py`, 11 `.json`, and 2 `.csv` files, including `search.py`, `core.py`, `design_system.py`, `preview.py`, `reasoning_contract.py`, `validate_data.py`, and `scripts/tests/`).
- `data/` (40 files: 36 `.csv` and 4 `.json` files, ~3.2 MB).

## Local changes

- `SKILL.md`: rewritten as a static reference-only skill so it no longer instructs running `scripts/search.py`, `--design-system`, `--persist`, `--output-dir`, `--preview`, `--tokens`, `--domain`, or `--stack`, and points directly to `references/quick-reference.md` (240 guidelines across 10 categories) and `references/pro-rules.md`. Added `license: MIT` frontmatter, cross-links to `domain-vocabulary`, `visual-motion-vocabulary`, and the vendored motion/design skills, and replaced all em dashes with plain punctuation.
- `references/pro-rules.md`: replaced 3 em dashes with plain punctuation (lines 5, 15, 72, including updating the matching table-of-contents anchor) and replaced the `--domain ux` search checkbox in the Pre-Delivery Checklist (line 77) with a direct review of `references/quick-reference.md`.
- `references/quick-reference.md`: replaced 4 em dashes with plain punctuation (lines 1, 3, 123, 171), updated the guideline count to 240, removed remaining references to `data/*.csv`, `--domain`, and `--design-system` (lines 3, 92 `style-match`, 95 `color-palette-from-product`), and cross-linked `parallax-subtle` (line 157) to `../../visual-motion-vocabulary/SKILL.md#composition-and-depth` and `progressive-disclosure` (line 187) to `../../domain-vocabulary/SKILL.md#ux`.
