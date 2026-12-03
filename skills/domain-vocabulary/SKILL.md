---
name: domain-vocabulary
description: >-
  Shared glossary and applicability checklist of high-leverage domain terms
  across game feel, UX, and formal verification (TLA+). Use when planning,
  designing, reviewing, or describing changes where naming the exact concept
  sharpens decisions, exposes subtle failure modes, or guards against vacuous
  invariants.
license: MIT
compatibility: Works in any agent that supports Agent Skills or references SKILL.md from AGENTS.md. No scripts or external tools required.
metadata:
  author: Nitesh Rijal
  version: "0.1.0"
---
# Domain vocabulary

Shared terms for planning, reviewing, and describing changes across game feel, UX, and formal verification. You can only ask for what you can imagine; naming the exact concept early turns vague instincts into concrete checks. Inspired by [@poteto's "learn new words" post](https://x.com/poteto/status/2128224903812006072).

## How to use this skill

- **Name the matching term** in plans and PR descriptions whenever one applies.
- **Flag, do not change code unprompted.** Point out where a term applies and what to check, but do not alter code outside the requested scope just because a term fits. Note it in the plan, review, or follow-ups instead.
- **Keep the list short.** Add a term only when naming it changes an engineering or product decision. Skip terms that only add jargon.

## Glossary and checklist

Scan the relevant section during planning, design review, or PR review.

### Game feel

- **Coyote time**
  - **Definition:** A short grace window after a character leaves a ledge during which a jump input still succeeds.
  - **Applies when:** Implementing platformer jumping, ledge-edge movement, or forgiving input windows right after a state closes.
  - **What to check:** Leaving a ledge without jumping starts a bounded timer (typically 80 to 150 ms), landing resets it, and jumping consumes it so a second jump cannot fire during the window.
- **Hitstop**
  - **Definition:** A brief pause in animation or simulation at the moment of heavy contact so hits feel weighty and readable.
  - **Applies when:** Adding combat strikes, parries, collisions, or critical hits where impact weight and clarity matter.
  - **What to check:** Pause duration scales with hit weight (typically 2 to 6 frames at 60 fps), audio and UI stay coherent, and player inputs pressed during the freeze are buffered rather than dropped.
- **Impact frame**
  - **Definition:** One or a few high-contrast visual frames inserted at the moment of impact to accentuate force.
  - **Applies when:** Designing heavy hits, explosions, boss transitions, or dramatic visual payoffs.
  - **What to check:** The flash lasts 1 to 3 frames, stays legible on target screens, and respects reduced-motion or photosensitivity settings.

### UX

- **Perceived latency**
  - **Definition:** How fast an interaction feels to the user, shaped by immediate feedback and transition pacing rather than raw backend time alone.
  - **Applies when:** Building navigation, search, form submissions, media loading, or any action that waits on network, disk, or heavy computation.
  - **What to check:** Feedback appears within ~100 ms (pressed state, transition, skeleton, or progress indicator), fast responses avoid jarring spinner flicker, and layout does not jump when data arrives.
- **Optimistic UI**
  - **Definition:** Updating the interface immediately as if a write succeeded, then reconciling or rolling back when the server responds.
  - **Applies when:** Implementing frequent, low-risk mutations such as toggles, likes, bookmarks, checklists, or inline edits.
  - **What to check:** Failed requests roll back cleanly to confirmed state with a clear error, repeated triggers are idempotent or debounced, and high-stakes actions (payments, deletes, permissions) wait for confirmation unless explicitly requested.
- **Graceful degradation**
  - **Definition:** Falling back to a reduced but working experience when a dependency, feature, device capability, or network connection fails.
  - **Applies when:** Integrating external APIs, flaky or offline networks, optional browser/OS APIs, or AI and media services.
  - **What to check:** Core flows still complete or fail with an actionable recovery path when the dependency errors or times out, with no blank screen or silent hang.
- **Progressive disclosure**
  - **Definition:** Showing only the primary controls and information needed now, revealing secondary details and advanced options on demand.
  - **Applies when:** Designing onboarding, settings screens, multi-step forms, dashboards, or dense inspection views.
  - **What to check:** The default view stays focused on the primary task, secondary controls stay discoverable in one or two steps, and hiding an option never hides a required input or destructive consequence.
- **Information scent**
  - **Definition:** The visual and textual cues (labels, previews, hierarchy, metadata) that let users predict what lies behind a link or control before clicking.
  - **Applies when:** Naming navigation items, buttons, tabs, card summaries, search results, or empty states.
  - **What to check:** Labels match the destination's actual heading and outcome, nearby actions are distinguishable without clicking, and users do not have to bounce back and forth to find the right screen.

### Formal verification

> **Hard rule (TLA+):** Every TLA+ invariant needs a reachability or non-vacuity check, such as a witness state (for example checking `~Witness` so TLC produces a trace) or a deliberately violated canary property that TLC must find. A passing TLC run without a non-vacuity check does not prove the invariant was exercised.

- **Liveness**
  - **Definition:** A temporal property stating that something good eventually happens (such as a request eventually completing or a queue eventually draining).
  - **Applies when:** Modeling retries, queues, workflows, locks, or distributed protocols where making progress matters alongside avoiding bad states.
  - **What to check:** State the required fairness assumption (`WF` or `SF`) explicitly, verify TLC checks the temporal property under that assumption, and confirm the real runtime can uphold that fairness.
- **Deadlock freedom**
  - **Definition:** A guarantee that no reachable non-terminal state leaves the system with zero enabled next steps.
  - **Applies when:** Modeling multi-actor protocols, handshakes, locks, bounded queues, or lifecycle state machines.
  - **What to check:** Keep TLC deadlock checking enabled; if valid terminal states exist, model them explicitly (such as a `Done /\ UNCHANGED vars` disjunct in `Next`) instead of disabling deadlock detection globally.
- **Linearizability**
  - **Definition:** A consistency guarantee that every concurrent operation appears to take effect atomically at a single instant between its invocation and response, matching a sequential specification.
  - **Applies when:** Designing shared mutable state, caches, distributed stores, idempotent APIs, or concurrent reads and writes over the same record.
  - **What to check:** Identify the linearization point for each operation, check concurrent interleavings against a sequential reference model, and name any weaker guarantee (such as eventual consistency or read-your-writes) if linearizability is not intended.
- **Vacuously true**
  - **Definition:** An implication, quantifier, or invariant that passes only because its precondition never holds or its target states are never reached.
  - **Applies when:** Writing TLA+ invariants (`P => Q`, `\A x \in S : ...`), temporal properties, property-based tests, or guarded assertions.
  - **What to check:** Apply the TLA+ hard rule above (witness state or violated canary property that TLC must find), and verify that guarded branches and quantified domains are non-empty in reachable states.
