# skills

Agent skills for keeping a daily log, turning it into a wiki, sharing concise domain and visual-motion vocabularies, and applying vetted third-party UI, design, and motion craft skills across projects. This is a reference repo: it shows how the author does it, and it works if you want to copy it.

### First-party skills

- **daily-log-setup**: a one-time interview. It asks about your notes tool, vault layout, agent sessions, connectors, and rules, writes your config, installs the skills, and sets a schedule.
- **daily-log**: the runner. Each night it reads your agent sessions and other sources, redacts secrets, and writes one note for the day.
- **wiki-synthesis**: a weekly step. It reads the new daily logs and updates a wiki (entities, projects, decisions, an index) in the style you picked.
- **domain-vocabulary**: a short shared glossary and checklist of high-leverage terms across game feel, UX, and formal verification (TLA+), with triggers, checks, and a non-vacuity rule for TLA+ invariants. Load it in any project or reference it from `AGENTS.md`.
- **visual-motion-vocabulary**: a shared glossary of 12 visual, lighting, and motion techniques (color script, parallax layers, atmospheric perspective, squash and stretch, rim lighting, bloom, and more) for making UIs, games, animations, and AI video prompts look or move better without vague style words. Cross-links `domain-vocabulary`.

### Vendored design and motion skills (markdown-only, pinned)

Each vendored skill includes its upstream license and a `SOURCE.md` recording its upstream repository, pinned commit SHA, dropped files, and local sanitization changes (all scripts, hooks, remote fetches, and binaries removed).

- **frontend-design** (from `anthropics/skills`, Apache-2.0): concise studio guidance for distinctive visual direction, typography, restraint, copywriting, and self-critique when designing new UI or reshaping an existing one.
- **hallmark** (from `Nutlope/hallmark`, MIT, markdown-only): anti-slop quality floor, landing-page structure, 21 macrostructures, 50 material themes, and manual gate checklists (`references/gates.md`) for websites, landing pages, and redesigns.
- **ui-ux-pro-max** (from `nextlevelbuilder/ui-ux-pro-max-skill`, MIT, references-only): 10-category prioritized UX/UI checklist, 240 static UX and app-interface guidelines (`references/quick-reference.md`), and a native/mobile app polish and pre-delivery checklist (`references/pro-rules.md`).
- **emil-design-eng** (from `emilkowalski/skills`, MIT): decision-ordered web UI motion and interaction polish (whether to animate, tool, properties, easing, duration, exits, recipes, and techniques).
- **improve-animations** (from `emilkowalski/skills`, MIT): six modes (`review`, `audit`, `find`, `remove`, `interrupt`, `performance`) for auditing, pruning, and fixing existing UI animations.
- **animate-expo** (from `emilkowalski/skills`, MIT): React Native and Expo animation and gesture craft with Reanimated, Gesture Handler, Expo Router, and `expo-haptics`.
- **mobile-native** (from `emilkowalski/skills`, MIT): CSS and meta-tag fixes that make a web app feel native on phones (hover gating, tap highlight, `dvh`, safe areas, scroll chaining, touch ergonomics).
- **gestures** (from `emilkowalski/skills`, MIT): physical 1:1 finger tracking, velocity-seeded spring release, snap points, rubber-banding, and interruptible drawers/sheets.
- **choreograph** (from `emilkowalski/skills`, MIT): coordinating multi-element animations, overlap vs sequence decisions, synced secondary motion, and exit choreography.

The skills follow the open [Agent Skills](https://agentskills.io/specification) format. They run in any agent that supports it. The daily-log skills schedule wherever your runtime or your OS can.

## Install

With the [`skills`](https://github.com/vercel-labs/skills) CLI (needs Node.js 22.20 or later):

```bash
npx skills add openrijal/skills --list                                      # see what is in the repo
npx skills add openrijal/skills --skill '*'                                 # install all skills
npx skills add openrijal/skills --skill domain-vocabulary                   # install just domain-vocabulary
npx skills add openrijal/skills --skill visual-motion-vocabulary            # install just visual-motion-vocabulary
npx skills add openrijal/skills --skill frontend-design hallmark            # install specific design skills
npx skills add openrijal/skills --skill domain-vocabulary -g -a claude-code # one skill, global, one agent
```

Or copy by hand. Each folder in `skills/` is a complete skill. Put the folders in your agent's skills folder:

| Agent | Project folder | Global folder |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.agents/skills/` | `~/.cursor/skills/` |
| Hermes Agent | `.hermes/skills/` | `~/.hermes/skills/` |
| OpenClaw | `skills/` | `~/.openclaw/skills/` |

Folders come from the `skills` CLI's agent table. For daily logging, install all three daily-log skills (`daily-log-setup`, `daily-log`, and `wiki-synthesis`), because they share templates and scripts. The vocabulary, design, and motion skills can be installed individually (install `domain-vocabulary` and `visual-motion-vocabulary` alongside design skills if you want local relative cross-links to resolve).

## Which design skill to load for UI work

Load only the skill that matches the current UI job rather than loading every design skill at once:

| UI job | Load this skill | Why |
| --- | --- | --- |
| Naming exact UX, game-feel, or TLA+ concepts in plans and reviews | `domain-vocabulary` | Shared terms and concrete checks (perceived latency, optimistic UI, progressive disclosure, information scent, hitstop, TLA+ non-vacuity) |
| Turning vague "make it look or move better" requests into named visual or motion techniques | `visual-motion-vocabulary` | Concrete technique names across UI, games, animation, and AI video (color script, parallax layers, squash and stretch, secondary motion, rim lighting, bloom) |
| Establishing a distinctive visual direction, palette, typography, and copy on a new UI or reshape | `frontend-design` | Short studio-style art direction and self-critique without templated AI defaults |
| Building a new marketing site, landing page, or full Hallmark redesign with a strict anti-slop floor | `hallmark` | Hard design floor, 21 page macrostructures, 50 material themes, and manual gate checks (`references/gates.md`) |
| Checking UX, accessibility, responsive layout, forms, navigation, charts, or native app polish before delivery | `ui-ux-pro-max` | Priority 1-10 UX/UI checklist, 240 static guidelines (`references/quick-reference.md`), and mobile/native pre-delivery checklist (`references/pro-rules.md`) |
| Building or polishing a single web UI animation, transition, hover/press state, modal, popover, or toast | `emil-design-eng` | Frequency/purpose gates, tool choice, exact easing/duration tables, and recipes |
| Reviewing, auditing, removing, fixing interruption bugs, or debugging jank in existing web animations | `improve-animations` | Six targeted passes (`review`, `audit`, `find`, `remove`, `interrupt`, `performance`) |
| Coordinating multi-element sequences, staggers, view swaps, and synced secondary motion | `choreograph` | Lead/support casting, overlap vs sequence rules, and exit choreography |
| Implementing drag, swipe, fling, drawer, sheet, or hold-to-confirm interactions on the web | `gestures` | 1:1 pointer tracking, velocity-seeded spring release, rubber-banding, and interruptibility |
| Making a mobile web app or PWA feel native on phones | `mobile-native` | Hover gating, `dvh`, safe areas, tap delay, scroll chaining, and real-device checks |
| Building animations, gestures, sheets, screen transitions, or haptics in React Native / Expo | `animate-expo` | UI-thread Reanimated, Gesture Handler, Expo Router, and `expo-haptics` guidance and recipes |

Note: the report-only `impeccable-audit`, `impeccable-critique`, and `impeccable-clarify` review skills are vendored in Grok Bot rather than in this repository.

## Using the vocabulary skills

Install `domain-vocabulary` or `visual-motion-vocabulary` globally or per project, or point to them from a project's `AGENTS.md`:

```markdown
When planning or reviewing game-feel, UX, or TLA+ work, read the `domain-vocabulary` skill.
When improving UI, game, animation, or AI video visual craft and motion, read the `visual-motion-vocabulary` skill.
```

## Quick start (daily log)

1. Tell your agent: "Run the daily-log-setup skill."
2. Answer the questions, one at a time. It never changes your notes without a yes.
3. Look at the dry-run note it writes for yesterday. Check it for anything private.
4. Accept the schedule it proposes, or schedule it yourself with [`schedulers.md`](skills/daily-log/references/schedulers.md).

Your answers go in `daily-log.config.yaml`, `rules.md`, and `deny.txt`, in `<vault>/.daily-log/` or `~/.config/daily-log/`. That folder is outside the skills, so `npx skills update` replaces skill files without touching your config.

## Vault layouts

Setup asks which you want. It only creates folders that are missing, never moves or renames files, and never overwrites an existing `AGENTS.md` or `README.md`.

- **Keep yours.** The log goes in one folder you name.
- **PARA** (the default for a new vault): `1-Projects`, `2-Areas`, `3-Resources`, `4-Archives`. Logs go in `4-Archives/Logs/`.
- **IPARAW**, the variant the author uses: PARA with an Inbox in front and a Wiki at the end.
- **A plain folder.**

Why IPARAW:

```
0-Inbox/      incoming ideas, drafts, and anything else that needs a human to review it
1-Projects/
2-Areas/
3-Resources/
4-Archives/   generated logs live here, in 4-Archives/Logs/
5-Wiki/       distilled from the logs, later
```

Agents may drop drafts or ideas into the Inbox for review. They never treat Inbox content as settled. They never synthesize it into the Wiki until a person has moved it out. They never write daily logs there. Logs are evidence, so they go to the Archives, and the Wiki is distilled from them on a schedule. Capture is cheap, review is human, and durable notes come from evidence.

## Wiki styles

If you pick IPARAW, or any layout with a wiki folder, setup asks for a style. The `wiki-synthesis` skill reads logs written since the last synthesis and updates or creates pages. It runs weekly, by default on Sunday.

1. **Karpathy's LLM wiki.** Raw sources stay untouched. The model maintains Markdown pages, an `index.md`, and an append-only `log.md`, guided by a schema file. [Source](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
2. **Garry Tan's GBrain style.** Each page has current "compiled truth" above a rule and an append-only timeline below, filed by a resolver. Only the page style is used, not the GBrain software. [Source](https://github.com/garrytan/gbrain).
3. **None.** The logs work on their own.

In both styles, the synthesis links every claim to its daily note, writes only between `<!-- wiki:start -->` and `<!-- wiki:end -->`, never deletes your text, and uses the same redaction pass.

## Sample

From [`examples/sample-vault`](examples/sample-vault). Everything in it is fictional.

```markdown
# 2026-03-10 (Tuesday) Daily Log

## Summary
- Fixed the retry backoff bug in Widget API and opened a PR for review.
- Decided to keep the queue on the existing worker pool instead of adding a second service.

## Code
- PR opened: [Cap retry jitter and add regression test](https://github.com/example-org/widget-api/pull/42)

## Sources
| Source | Result |
| --- | --- |
| Claude Code | 2 sessions, 14 messages |
| Slack | not enabled |
```

The Sources table is required. If a source returns nothing, the note says so and names the path it searched. The runner never quietly writes a thin log.

## Tested runtimes

Honest status. "Checked" means the file formats and command flags were compared against the installed version and the docs. No runtime has run this on a schedule for a full week in this repo.

| Runtime | Status | Notes |
| --- | --- | --- |
| Claude Code | Tested by design | Session format checked against 2.1.322. Headless flags checked against `claude --help` and the docs. |
| Codex CLI | Tested by design | Session format checked against codex-cli 0.167.1. `codex exec` flags checked against `--help`. |
| Grok Bot | Tested by design | Reads its own transcripts with built-in tools, so it needs no session path. Uses its routines for scheduling. |
| Hermes Agent | Untested | Scheduling command checked against 0.22.7 `--help`. Session store is a SQLite file, schema not inspected. |
| OpenClaw | Untested | Scheduling command checked against 2026.10.10 `--help`. Session location not found. |
| Cursor, Gemini CLI, Aider, others | Untested | Contributions welcome. |

If you get one working, open a pull request with the version you tested and what you changed in [`session-sources.md`](skills/daily-log/references/session-sources.md).

## Safety

Session history is full of pasted keys, tokens, and private work. Treat this tool with care.

- **Read-only.** The runner never posts, sends, comments, or changes anything outside your notes folder.
- **Redaction.** All session and chat text goes through [`redact.py`](skills/daily-log/scripts/redact.py) before it reaches a note. It masks common key and token formats, private key blocks, `password=` style lines, long random strings, and your own deny-list. It errs on the side of masking, so it may hide harmless text such as `password: required`. It keeps git SHAs, UUIDs, and URLs.
- **It is a safety net, not a guarantee.** Look at your first few notes. Add names, projects, and customers to `deny.txt`.
- **Filtered input.** The extractor keeps only user and assistant text. System prompts, tool output, and hidden reasoning never reach the note.
- **No skip-permissions flags.** Scheduled runs should use read-only or allow-listed tools. The examples in `schedulers.md` do.
- **Git is opt-in.** The runner commits only the note paths, and pushes only if you set `git.push: true` yourself.
- **Never share your config folder or your notes** without reading them first.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

The redaction test uses fake secrets of each type. Each one has a `<<>>` marker spliced in, so no scannable key sits in the repo. The test removes the marker, checks the secret is present, runs the redactor, and checks nothing survives. Other tests check that git SHAs, URLs, and UUIDs stay, that the extractor drops system prompts and tool output, and that every `SKILL.md` follows the spec.

## Layout

```
skills/
  animate-expo/
    SKILL.md, RECIPES.md, LICENSE, SOURCE.md
  choreograph/
    SKILL.md, RECIPES.md, LICENSE, SOURCE.md
  daily-log-setup/SKILL.md
  daily-log/
    SKILL.md
    scripts/        redact.py, extract_sessions.py
    references/     session-sources.md, schedulers.md, templates/
  domain-vocabulary/
    SKILL.md
  emil-design-eng/
    SKILL.md, TECHNIQUES.md, RECIPES.md, LICENSE, SOURCE.md
  frontend-design/
    SKILL.md, LICENSE.txt, SOURCE.md
  gestures/
    SKILL.md, LICENSE, SOURCE.md
  hallmark/
    SKILL.md, LICENSE, SOURCE.md
    references/     gates, layout, craft, macrostructures/, genres/, themes/ (markdown only)
  improve-animations/
    SKILL.md, AUDIT.md, FIND.md, INTERRUPT.md, PERFORMANCE.md,
    PLAN-TEMPLATE.md, REMOVE.md, REVIEW.md, RULES.md, LICENSE, SOURCE.md
  mobile-native/
    SKILL.md, LICENSE, SOURCE.md
  ui-ux-pro-max/
    SKILL.md, LICENSE, SOURCE.md
    references/     quick-reference.md, pro-rules.md
  visual-motion-vocabulary/
    SKILL.md
  wiki-synthesis/
    SKILL.md
    scripts/        redact.py (a copy, checked by a test)
    references/     style-karpathy.md, style-gbrain.md, templates/
examples/sample-vault/   fictional demo vault (IPARAW)
tests/
```

## License

First-party files in this repository are MIT licensed. Copyright (c) 2026 Nitesh Rijal. Vendored third-party skills under `skills/` retain their upstream licenses (Apache-2.0 for `frontend-design`; MIT for `hallmark`, `ui-ux-pro-max`, and the `emilkowalski/skills` subset), each recorded in its own `LICENSE`/`LICENSE.txt` and `SOURCE.md`.
