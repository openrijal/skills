# Comp before build: composing in pixels before composing in CSS

Loaded only when the user supplies visual comps or reference mockups before implementation. Upstream Hallmark included an image-generation script (`imagegen.mjs` via Together AI); that script and API integration are intentionally omitted in this vendored copy. Do not call external image-generation APIs or run bundled scripts from this skill. The comp step is never a blocker and never something to apologise for skipping.

A rendered comp carries mass, interval and alignment at a glance, which prose cannot; reproducing an approved image is easier than inventing a composition from a paragraph.

---

## § What the comp is, and is not

| It is | It is not |
| --- | --- |
| a composition proposal: mass, interval, alignment, where the eye lands first | a design system; the palette and pairing were settled in the Picks block and do not move |
| the first viewport only, at the surface's own dimensions | a full page; comping below the fold buys nothing |
| a target to reproduce in code, measured against | a texture source; nothing from the comp is ever embedded in the page |
| disposable once the build matches it | an asset; comps are not shipped and not committed |

**The comp does not get a vote on the Floor.** A mockup or generated image may contain eyebrows, a violet-to-cyan gradient, glassmorphism, or a fake browser window, because nothing in it has read the gates. Same rule as an archive exemplar: **take its composition, not its compliance.** A comp is never evidence that a gate is wrong, and "the comp had it" is not a waiver reason.

---

## § Comparing options

When the user supplies multiple comps, compare two (or three when the direction genuinely forks) varied on **one axis only** (where the weight sits, symmetry against asymmetry, type-led against image-led) while holding the system fixed.

Show the options side by side with one line each on what differs, then ask which one (or neither) to build. **Do not build past a comp the user has not chosen.**

---

## § Reproduction discipline

**A model reliably believes its recreation succeeded when it did not.** This is the failure mode that makes visual comparison worthless if unguarded, because the belief is what stops you looking.

So, before building anything below the fold:

1. Capture the built page at **exactly the comp's dimensions** (for example 1280x800) using the host's own screenshot tools.
2. Put the two side by side and answer three questions in writing, one line each:
   - **Mass.** Does the weight sit in the same place, at the same size, relative to the viewport?
   - **Interval.** Are the gaps between the major elements the same proportion of the height?
   - **Entry.** Does the eye land on the same element first?
3. Name the largest divergence and fix it, or state in one line why the built version is right and the comp was wrong. Both are legitimate. Silence is not.

The comp is the target, not the authority: reproducing a comp that misjudged the copy length is worse than diverging from it deliberately. What is banned is diverging without noticing.

Record it in the stamp: `comp: user-supplied · reproduced (checked at 1280x800)`, or `comp: skipped`.

---

## § The medium inventory

Before writing a line of the build, every region of an approved comp gets a written implementation medium. Six or eight regions, one line each, and it takes about a minute.

**The gate: a CSS gradient or a layered background is not a texture.** Writing "CSS" against a woven cloth, a sculpted panel, a printed halftone, a photographed material, or anything with grain is how a committed comp silently becomes a flat page with the same section order and none of its ambition. The inventory exists to make that substitution visible while it is still cheap.

| Medium | What it is right for |
| --- | --- |
| **Code** (CSS/SVG) | what the page *draws*: rules, type, geometry, diagrams, anything that animates or reacts, anything that must reflow |
| **Raster** (user-supplied) | what the world *paints*: material, grain, cloth, paper fibre, photography, painted or sculpted surfaces, real depth |
| **Neither** | the region the comp invented and the copy does not support. Cut it here, not after building it |

Two rules on top:

- **A raster region needs a real source:** a user-supplied asset or a real product capture (`imagery.md` § 1 and § 4). A photograph from memory is not a source, and a region the comp painted as a picture never becomes a drawing (80).
- **A region cannot change medium silently during the build.** Downgrading raster to CSS mid-build is the whole failure this section catches. Change it if the code argues for it, and say so in one line.

Ship the inventory as part of the comp message, under the comps:

```
Timetable          code      a real table, must reflow
Headline           code      type, must reflow
Rule under head    code      1px, tokenised
Next-race mark     code      the accent on one row, it moves once on load
Rower photograph   raster    user-supplied photo; keep in a data-slot until supplied
```
