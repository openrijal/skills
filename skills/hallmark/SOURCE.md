# Source

- **Upstream repository:** `Nutlope/hallmark` (`https://github.com/Nutlope/hallmark`)
- **Upstream path:** `skills/hallmark`
- **Pinned commit SHA:** `04977e15f3dfd6ee4b74c887dac3eb52665d6c92`
- **License:** MIT (see [`LICENSE`](LICENSE))

## Files dropped (85 files)

- `scripts/` (33 files): all Node scripts, tests, fixtures, and photo manifests (`sloplint.mjs`, `sloplint-render.mjs`, `theme.mjs`, `imagegen.mjs`, `install-hook.mjs`, `install.mjs`, `lint-hook.mjs`, `capture.mjs`, `picture.mjs`, `refcheck.mjs`, `photos.json`, `fixtures/**`, `*.test.mjs`).
- `agents/` (1 file): `agents/openai.yaml`.
- `references/themes/*.jpg` (50 files): theme preview images.
- `references/themes/index.json` (1 file): generated JSON index for `theme.mjs`.

All markdown reference files (`SKILL.md` and 100 files under `references/**/*.md`) are vendored.

## Local changes (19 files modified; 82 files unchanged)

Removed or neutralized all script invocations, hook installers, remote fetches, Together AI image-generation calls, Wikimedia Commons library calls, CDN hotlink suggestions, permission-widening hints, and dropped `.jpg` references, replacing script-based checks with manual checks against `references/gates.md`:

- `SKILL.md`: removed Together AI branding, `TOGETHER_API_KEY` (signal 9), `sloplint.mjs`, `theme.mjs`, `capture.mjs`, Wikimedia library, and `<slug>.jpg` instructions; replaced Floor item 16 and Step 7 with manual walks of `references/gates.md` and manual theme/token setup.
- `references/brand-truth.md`: removed remote website/CSS fetching; restricted protocol to local repository files and user-supplied brand values while retaining the "never theme a real brand from memory" rule and untrusted-data warning.
- `references/comp.md`: removed `TOGETHER_API_KEY` and `scripts/imagegen.mjs` calls (`§ The call` and `§ Generated stills`); kept visual comp comparison, reproduction discipline, and the medium inventory for user-supplied mockups.
- `references/flow.md`: removed `install-hook.mjs` (`PostToolUse` hook), `TOGETHER_API_KEY` / `imagegen.mjs`, `sloplint.mjs`, `theme.mjs`, `capture.mjs`, `picture.mjs`, `npm i -g puppeteer-core`, and permission-widening (`allow node *`) guidance; replaced sweeps with manual `gates.md` checks.
- `references/imagery.md`: removed Wikimedia photo library (`theme.mjs photos`, `--save`), `capture.mjs`, `TOGETHER_API_KEY` / `imagegen.mjs`, `hallmarkSlots` script references, and `cdn.simpleicons.org` remote hotlinking; directed agents to user-supplied local assets and host screenshot tools.
- `references/patterns.md`: replaced the Wikimedia Commons image URL and `theme.mjs photos` note with a local image path example (`./images/orchard-autumn-1280.jpg`).
- `references/redesign.md`: replaced `sloplint.mjs --before`, `theme.mjs scaffold`, and `sloplint --kept` commands with manual before/after inventory and `gates.md` verification.
- `references/direction.md`: replaced `theme.mjs scaffold --custom` and `theme.mjs check` commands with manual `tokens.css` setup and catalog checks.
- `references/fonts.md`: replaced `theme.mjs check --face` command with manual lookup in `references/themes/*.md`.
- `references/gates.md`: replaced `sloplint.mjs`, `hallmarkSlots`, theme preview picture, and library-photo mentions with manual gate verification; cross-linked `bloom` (gate 29) to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#lighting-and-effects).
- `references/craft.md`: cross-linked `parallax` (section 5) to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#composition-and-depth); updated section 9 F-check reference from `sloplint` to `gates.md` section 5.
- `references/export-formats.md`: removed `theme.mjs scaffold` and `sloplint` references.
- `references/responsive.md`: replaced `sloplint` mechanical check wording with manual source and viewport checks.
- `references/review-hero.md` and `references/review-finish.md`: removed references to dropped theme preview `.jpg` pictures and the dropped linter; anchored review inputs to the theme markdown file, HTML/CSS source, and captured screenshots.
- `references/macrostructures/08-photographic.md`, `references/macrostructures/11-catalogue.md`, and `references/themes/dusk.md`: replaced library-photograph phrasing with user-supplied photographs or type-led fallback.
- `references/themes/README.md`: removed `theme.mjs validate`, `theme.mjs index`, `theme.mjs scaffold`, `picture.mjs`, and `<slug>.jpg` instructions.
