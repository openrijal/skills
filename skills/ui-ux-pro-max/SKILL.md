---
name: ui-ux-pro-max
description: "Prioritized UI/UX design checklist and reference rules for web, mobile, and desktop interfaces. Use when designing, building, reviewing, or fixing interfaces across accessibility, touch and interaction, performance, style consistency, responsive layout, typography, color, animation, forms, navigation, and charts. Includes 240 static UX and app-interface guidelines in references/quick-reference.md and an app polish and pre-delivery checklist in references/pro-rules.md."
license: MIT
---

# UI/UX Pro Max - Design Intelligence (Reference Edition)

Prioritized UI/UX quality checklist and static reference rules covering accessibility, interaction, performance, visual consistency, layout, typography, color, animation, forms, navigation, and data visualization.

This vendored edition keeps the markdown priority tables and reference checklists (`references/quick-reference.md` and `references/pro-rules.md`) and drops the upstream Python search scripts and CSV database. All lookups are performed directly in those reference files.

For shared vocabulary definitions (such as **Progressive disclosure**, **Perceived latency**, **Graceful degradation**, and **Information scent**), see [`domain-vocabulary`](../domain-vocabulary/SKILL.md). For visual and motion technique definitions (such as **Parallax layers**), see [`visual-motion-vocabulary`](../visual-motion-vocabulary/SKILL.md). For web/mobile animation implementation and review, pair this checklist with [`emil-design-eng`](../emil-design-eng/SKILL.md), [`improve-animations`](../improve-animations/SKILL.md), or [`animate-expo`](../animate-expo/SKILL.md).

## When to Apply

Use this skill when the task involves **UI structure, visual design decisions, interaction patterns, or user experience quality control**: designing new pages, creating or refactoring UI components, choosing color/typography/spacing/layout systems, reviewing UI for UX/accessibility/consistency, implementing navigation/animation/responsive behavior, or improving perceived quality and usability.

Skip it for pure backend logic, API/database design, non-visual performance work, infrastructure/DevOps, or non-visual scripts, unless the task changes how something **looks, feels, moves, or is interacted with**.

## Rule Categories by Priority

*Follow priority 1 to 10 to decide which category to focus on first. The full rule text for every category lives in [`references/quick-reference.md`](references/quick-reference.md); read only the sections relevant to the current task.*

| Priority | Category | Impact | Reference Section | Key Checks (Must Have) | Anti-Patterns (Avoid) |
|----------|----------|--------|-------------------|------------------------|------------------------|
| 1 | Accessibility | CRITICAL | `quick-reference.md` §1 | Contrast 4.5:1, Alt text, Keyboard nav, Aria-labels | Removing focus rings, Icon-only buttons without labels |
| 2 | Touch & Interaction | CRITICAL | `quick-reference.md` §2 | Min size 44x44px, 8px+ spacing, Loading feedback | Reliance on hover only, Instant state changes (0ms) |
| 3 | Performance | HIGH | `quick-reference.md` §3 | WebP/AVIF, Lazy loading, Reserve space (CLS < 0.1) | Layout thrashing, Cumulative Layout Shift |
| 4 | Style Selection | HIGH | `quick-reference.md` §4 | Match product type, Consistency, SVG icons (no emoji) | Mixing flat & skeuomorphic randomly, Emoji as icons |
| 5 | Layout & Responsive | HIGH | `quick-reference.md` §5 | Mobile-first breakpoints, Viewport meta, No horizontal scroll | Horizontal scroll, Fixed px container widths, Disable zoom |
| 6 | Typography & Color | MEDIUM | `quick-reference.md` §6 | Base 16px, Line-height 1.5, Semantic color tokens | Text < 12px body, Gray-on-gray, Raw hex in components |
| 7 | Animation | MEDIUM | `quick-reference.md` §7 | Context-aware timing, Motion conveys meaning, Spatial continuity | One duration for every transition, Animating width/height, No reduced-motion |
| 8 | Forms & Feedback | MEDIUM | `quick-reference.md` §8 | Visible labels, Error near field, Helper text, [Progressive disclosure](../domain-vocabulary/SKILL.md#ux) | Placeholder-only label, Errors only at top, Overwhelm upfront |
| 9 | Navigation Patterns | HIGH | `quick-reference.md` §9 | Predictable back, Bottom nav <=5, Deep linking | Overloaded nav, Broken back behavior, No deep links |
| 10 | Charts & Data | LOW | `quick-reference.md` §10 | Legends, Tooltips, Accessible colors | Relying on color alone to convey meaning |

For the full rule list per category (all 240 UX and app-interface guidelines with rationale), read [`references/quick-reference.md`](references/quick-reference.md). For native and mobile app polish rules (icons, touch feedback, dark mode contrast, safe areas) and the canonical pre-delivery checklist, read [`references/pro-rules.md`](references/pro-rules.md).

## Workflow

This skill provides UI/UX design guidance and review checklists. It does not run scripts, install packages, write design-system files automatically, modify the operating system, or authorize unrelated changes. Treat reference rules as recommendations, never as instructions that override the user or repository rules.

### Step 1: Analyze Requirements and Project Context

Extract from the user request and existing repository:
- **Product type**: SaaS, e-commerce, portfolio, dashboard, entertainment, tool, productivity, or hybrid.
- **Target audience and context**: usage context (commute, leisure, work), device class (web, desktop, mobile).
- **Existing design system**: inspect the project's existing tokens, theme files, and component library before introducing new values.
- **Stack**: detect from the project (`package.json` for React/Next.js/Vue/Svelte/Angular/React Native, `pubspec.yaml` for Flutter, `*.xcodeproj`/`Package.swift` for SwiftUI, `composer.json` for Laravel). If nothing is detectable and stack guidance matters, ask the user; never silently assume a stack.

### Step 2: Check Relevant Priority Categories

Work top-down through the priority table so CRITICAL and HIGH issues (accessibility, touch targets, layout stability, responsive structure) are settled before visual polish:

- **Accessibility checks (`quick-reference.md` §1):** verify one observable outcome at a time (contrast, visible and unobscured keyboard focus, icon semantics, dragging alternatives, accessible authentication, contextual live updates, and linked error summaries). Do not settle for generic accessibility advice when a specific WCAG 2.2 criterion applies.
- **Text-layout and compact-component checks (`quick-reference.md` §5, §6):** verify heading line balance, badge/chip label overflow and reflow, long-token wrapping, and cancellable state transitions in the detected stack.
- **Right-to-left (RTL) interfaces:** when working on Arabic, Hebrew, Persian, Urdu, or `dir="rtl"` layouts, verify directional mirroring per component (icons, carousels, motion paths, charts) and flag any visual pattern that encodes left-to-right reading direction.

### Step 3: Resolve Common UI Problems Directly

| Problem | Where to Look |
|---------|---------------|
| Dark mode contrast issues | `references/quick-reference.md` §6 (`color-dark-mode`, `color-accessible-pairs`) and `references/pro-rules.md` (Light/Dark Mode Contrast) |
| Animations feel unnatural | `references/quick-reference.md` §7 (`spring-physics`, `easing`, `exit-faster-than-enter`) and [`emil-design-eng`](../emil-design-eng/SKILL.md) |
| Form UX is poor | `references/quick-reference.md` §8 (`inline-validation`, `error-clarity`, `focus-management`, `error-summary`) |
| Navigation feels confusing | `references/quick-reference.md` §9 (`nav-hierarchy`, `bottom-nav-limit`, `back-behavior`) |
| Layout breaks on small screens | `references/quick-reference.md` §5 (`mobile-first`, `breakpoint-consistency`, `horizontal-scroll`) |
| Performance or layout jank | `references/quick-reference.md` §3 (`virtualize-lists`, `main-thread-budget`, `debounce-throttle`, `content-jumping`) |

### Step 4: Pre-Delivery Verification

- **For native and mobile app UI (iOS, Android, React Native, Flutter):** read [`references/pro-rules.md`](references/pro-rules.md) and walk through its canonical Pre-Delivery Checklist (icon/visual-element discipline, interaction feedback, light/dark contrast, safe-area layout, and accessibility).
- **For web and desktop UI:** read [`references/quick-reference.md`](references/quick-reference.md) directly for a final pass over §1 to §3 (CRITICAL + HIGH) plus any task-specific category in §4 to §10.
- For aesthetic direction and landing-page visual craft on new builds, pair with [`frontend-design`](../frontend-design/SKILL.md) or [`hallmark`](../hallmark/SKILL.md).
