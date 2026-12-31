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

## Local changes (74 files modified; 27 files unchanged)

Removed or neutralized all script invocations, hook installers, remote fetches, Together AI image-generation calls, Wikimedia Commons library calls, remote font CDN `<link>` defaults, CDN hotlink suggestions, permission-widening hints, and dropped `.jpg`/scaffold references, replacing script-based checks with manual checks against `references/gates.md`:

- `SKILL.md`: removed Together AI branding, `TOGETHER_API_KEY` (signal 9), `sloplint.mjs`, `theme.mjs`, `capture.mjs`, Wikimedia library mentions, CLI scope flags, and `<slug>.jpg` instructions; replaced Floor item 16 and Steps 6-7 with manual walks of `references/gates.md`, manual theme/token setup, and the explicit manual capture matrix (`375 x 812`, `1280 x 800`, `1440 x 900`, `1920 x 1080` for hero; three desktop folds plus `1440`/`375` full-page plus CSS source for finish).
- `references/brand-truth.md`: removed remote website/CSS fetching; restricted protocol to local repository files and user-supplied brand values while retaining the "never theme a real brand from memory" rule and untrusted-data warning.
- `references/comp.md`: removed `TOGETHER_API_KEY` and `scripts/imagegen.mjs` calls (`§ The call` and `§ Generated stills`); kept visual comp comparison, reproduction discipline, and the medium inventory for user-supplied mockups.
- `references/flow.md`: removed `install-hook.mjs` (`PostToolUse` hook), `TOGETHER_API_KEY` / `imagegen.mjs`, `sloplint.mjs`, `theme.mjs`, `capture.mjs`, `picture.mjs`, `npm i -g puppeteer-core`, and permission-widening (`allow node *`) guidance; replaced sweeps with manual `gates.md` checks.
- `references/imagery.md`: removed Wikimedia photo library (`theme.mjs photos`, `--save`), `capture.mjs`, `--selector`, `TOGETHER_API_KEY` / `imagegen.mjs`, `hallmarkSlots` script references, scaffold references, and `cdn.simpleicons.org` remote hotlinking; directed agents to user-supplied local assets and host screenshot tools.
- `references/patterns.md`: replaced the Wikimedia Commons image URL and `theme.mjs photos` / scaffold notes with local image path examples (`./images/orchard-autumn-1280.jpg`) and manual `tokens.css`/`base.css` setup.
- `references/redesign.md`: replaced `--url` live-site audits, `sloplint.mjs --before`, `theme.mjs scaffold`, `--prompt`, and `sloplint --kept` commands with local-source/supplied-capture audits, manual theme matching, manual before/after inventory, and `gates.md` verification.
- `references/direction.md`: replaced `theme.mjs scaffold --custom` and `theme.mjs check` commands with manual `tokens.css` setup and catalog checks.
- `references/fonts.md`: replaced `theme.mjs check --face` command with manual lookup in `references/themes/*.md`; changed default font source from external CDNs to local/self-hosted project fonts and removed Fontshare `<link>` / `<link rel="preconnect">` directives.
- `references/gates.md`: replaced `sloplint.mjs`, render-tier, `hallmarkSlots`, `theme.mjs photos`, `capture.mjs`, theme preview picture, and library-photo mentions with manual gate verification; aligned Gate 84's judged clause with local-only capture and URL-only fallback; specified exact hero (`375 x 812`, `1280 x 800`, `1440 x 900`, `1920 x 1080`) and finish (`1280 x 800`, `1440 x 900`, `1920 x 1080` folds + `1440`/`375` full pages, keeping app-screen and polish exceptions) captures plus CSS source handoff in section 6; cross-linked `bloom` (gate 29) to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#lighting-and-effects).
- `references/craft.md`: cross-linked `parallax` (section 5) to [`../visual-motion-vocabulary/SKILL.md`](../visual-motion-vocabulary/SKILL.md#composition-and-depth); updated scaffold, render-tier, and `sloplint` F-check references to `tokens.css`/`base.css` and `gates.md` section 5.
- `references/dark-mode.md`: removed render-tier and photo-library phrasing in favor of manual dual-mode gate verification and user-supplied photographs.
- `references/design-md.md`, `references/export-formats.md`, `references/interaction-and-states.md`, `references/layout.md`, `references/responsive.md`: replaced scaffold, `--dir`, and `sloplint` references with manual `tokens.css` / `base.css` authoring and manual source/viewport checks.
- `references/scroll-choreography.md`: replaced `sloplint`'s F8 check with manual verification against `gates.md` section 5 (F8).
- `references/review-hero.md` and `references/review-finish.md`: removed references to dropped theme preview `.jpg` pictures and the dropped linter; anchored review inputs to the four hero viewports (`375 x 812`, `1280 x 800`, `1440 x 900`, `1920 x 1080`), the theme markdown file, HTML/CSS source, and captured screenshots.
- `references/macrostructures/08-photographic.md`, `references/macrostructures/10-specimen.md`, and `references/macrostructures/11-catalogue.md`: replaced library-photograph phrasing with user-supplied photographs or type-led fallback.
- `references/themes/README.md`: removed `theme.mjs validate`, `theme.mjs index`, `theme.mjs scaffold`, `picture.mjs`, `<slug>.jpg`, and external CDN font-link instructions.
- `references/themes/*.md` (all 50 theme files): replaced Google Fonts and Fontshare `<link href="https://...">` blocks in `## Build hint` with plain local font family and weight notes; additionally quoted `material:` in `references/themes/terminal.md` for valid YAML parsing and replaced a library-photograph mention in `references/themes/dusk.md`.
