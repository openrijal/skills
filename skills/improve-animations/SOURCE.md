# Source

- **Upstream repository:** `emilkowalski/skills` (`https://github.com/emilkowalski/skills`)
- **Upstream path:** `skills/improve-animations`
- **Pinned commit SHA:** `3ee2f065beba5b627beba0217d79d17b9c2a8423`
- **License:** MIT (copied from upstream repository root to [`LICENSE`](LICENSE))

## Files dropped

None. (`SKILL.md`, `AUDIT.md`, `FIND.md`, `INTERRUPT.md`, `PERFORMANCE.md`, `PLAN-TEMPLATE.md`, `REMOVE.md`, `REVIEW.md`, and `RULES.md` are all vendored.)

## Local changes

Replaced 96 em dashes with plain punctuation to comply with `tests/test_repo.py` (`test_no_em_dashes_in_prose`), and neutralized one external curve-lookup instruction:

- `AUDIT.md`: 14 em dashes across 11 lines.
- `FIND.md`: 28 em dashes across 27 lines.
- `PLAN-TEMPLATE.md`: 8 em dashes across 7 lines.
- `REMOVE.md`: 20 em dashes across 18 lines.
- `REVIEW.md`: 26 em dashes across 25 lines.
- `RULES.md`: neutralized the external curve-lookup instruction (`easing.dev` / `easings.co`, line 38) to reuse codebase easing tokens or table curves instead.

Unchanged from upstream: `SKILL.md`, `INTERRUPT.md`, `PERFORMANCE.md`.
