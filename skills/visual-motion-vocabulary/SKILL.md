---
name: visual-motion-vocabulary
description: >-
  Shared glossary of 12 visual, lighting, and motion techniques (color script,
  parallax layers, atmospheric perspective, inverse kinematics, squash and
  stretch, secondary motion, procedural wind, rim lighting, volumetric light,
  particle systems, hit stop, bloom). Use when asked to make a UI, game,
  animation, or AI video prompt look or move better so you name the exact
  technique and where it goes instead of using vague style words.
license: MIT
compatibility: Works in any agent that supports Agent Skills or references SKILL.md from AGENTS.md. No scripts or external tools required.
metadata:
  author: Nitesh Rijal
  version: "0.1.0"
---
# Visual and motion vocabulary

Shared visual, lighting, and motion terms for turning vague "make it look or move better" requests into concrete techniques across UI, games, animation, and AI video prompts. Adapted from a term list shared in an Instagram post by `@nickintheloop`, rewritten here in our own words for agent workflows.

For game feel mechanics (such as coyote time, hitstop, and impact frames), UX, and formal verification terms, see the companion [`domain-vocabulary`](../domain-vocabulary/SKILL.md) skill. **Hit stop** below links directly to `domain-vocabulary`'s existing **Hitstop** entry instead of redefining it.

## How to use this skill

- **Replace vague style words with a named technique and target.** When someone asks to make a screen, shot, or interaction "pop", "feel smoother", or "look more cinematic", diagnose the symptom below and name the specific technique and where it belongs.
- **Match the requested scope.** Apply techniques directly when asked to design, implement, or write prompts. During planning or reviews, flag where a technique fits without editing unrelated code unprompted.
- **Respect readability and accessibility.** In interactive UIs and games, honor `prefers-reduced-motion`, keep contrast legible, and avoid decorative motion or glow that obscures controls or text.
- **Keep shared terms upstream.** Propose shared additions in `openrijal/skills`; put project-specific visual rules in that project's `AGENTS.md`, not in an installed copy of this skill (which `npx skills update` overwrites).

## How to phrase a request

Use the pattern: **[technique] + [exact element or layer] + [trigger, timing, or visual constraint]**.

- Instead of "make the buttons feel nicer", say: **"Add squash and stretch to the buttons when I tap them."**
- Instead of "make the hero look less flat", say: **"Split the hero artwork into three parallax layers on scroll and add subtle atmospheric perspective to the farthest backdrop."**
- Instead of "make the character stand out more in the video prompt", say: **"Add warm rim lighting along the subject's left silhouette edge against the dark alleyway."**

## Glossary

Scan by symptom when diagnosing why a screen, game scene, animation, or generated shot feels flat, stiff, or lifeless.

### Composition and depth

- **Color script**
  - **Symptom it fixes:** Colors feel random. Plan a palette and mood for each scene or screen.
  - **What it is:** A sequence-level plan of hue, saturation, value, and lighting mood mapped across screens, levels, or shots before polishing individual elements so color directs focus and emotional pacing.
  - **Where it applies:**
    - **UI:** Defining cohesive surface, accent, and mood shifts across onboarding, primary workspaces, success moments, and warning states.
    - **Game:** Planning palette transitions across biomes, times of day, or boss phases so progression reads immediately.
    - **Animation:** Blocking a beat-by-beat color board from opening setup through climax and resolution.
    - **AI video prompt:** Stating the palette progression across shots, such as cool muted slate outdoors shifting to warm amber tungsten inside.
  - **Example phrasing:** "Create a color script across our onboarding, active workspace, and error states so each screen has a clear mood while keeping primary actions high-contrast."

- **Parallax layers**
  - **Symptom it fixes:** It looks flat.
  - **What it is:** Splitting a composition into foreground, midground, and background planes that move at different speeds relative to camera, scroll, or pointer motion to create an immediate sense of depth.
  - **Where it applies:**
    - **UI:** Scroll-linked hero illustrations, layered feature cards, or subtle pointer-reactive header backdrops.
    - **Game:** Side-scrolling worlds, 2.5D stages, and title-screen backdrops with distinct scroll multipliers per depth plane.
    - **Animation:** Multiplane camera pans where distant scenery drifts slowly behind faster midground and foreground elements.
    - **AI video prompt:** Requesting a lateral tracking shot where foreground silhouettes pass quickly across a slower midground and near-still horizon.
  - **Example phrasing:** "Separate the landing hero illustration into three parallax layers on scroll, moving the far backdrop at 0.2x and the foreground accents at 1.1x."

- **Atmospheric perspective**
  - **Symptom it fixes:** Everything looks equally close.
  - **What it is:** Lowering contrast, softening detail, and shifting distant layers toward the ambient haze or sky hue so the eye separates near subjects from far space.
  - **Where it applies:**
    - **UI:** Receding background artwork, stacked depth backdrops, or map views where distant layers drop in contrast and saturation behind the active surface.
    - **Game:** Distance fog, aerial haze across terrain, and desaturated far geometry so playable characters and hazards read cleanly in the foreground.
    - **Animation:** Tinting distant skylines, mountains, or background crowds toward the sky tone with lighter edges than foreground actors.
    - **AI video prompt:** Specifying soft distance mist that mutes far ridges and buildings while keeping the foreground subject sharp and high-contrast.
  - **Example phrasing:** "Apply atmospheric perspective to the distant city skyline by reducing its contrast and blending it 30% toward the horizon mist color."

### Motion and physicality

- **Inverse kinematics**
  - **Symptom it fixes:** Limbs move stiffly.
  - **What it is:** Solving joint angles automatically from a desired end-effector target (such as a foot planting on a step or a hand grabbing a handle) rather than animating every bone rotation by hand.
  - **Where it applies:**
    - **UI:** Articulated mascot hands, pointer-tracking characters, or interactive SVG/Canvas rigs that reach smoothly toward hovered controls.
    - **Game:** Planting feet on uneven terrain and stairs, aligning hands to ladders or tools, and aiming arms toward targets.
    - **Animation:** Grounded walk cycles, weight shifts, and object pickups where hands or feet stay locked to contact surfaces while the torso moves.
    - **AI video prompt:** Describing grounded, weight-bearing limb contact (for example, feet planting squarely on uneven stone steps as the knees bend naturally) to avoid stiff or floating motion.
  - **Example phrasing:** "Use inverse kinematics on the character's legs so each foot plants cleanly on sloped terrain instead of hovering or clipping."

- **Squash and stretch**
  - **Symptom it fixes:** Movement has no weight.
  - **What it is:** Briefly compressing a shape on impact and elongating it along its path of travel while keeping its overall volume consistent, conveying mass, speed, and elasticity.
  - **Where it applies:**
    - **UI:** Tactile button taps, bouncy toggles, drag-and-drop snaps, and notification badges settling into place.
    - **Game:** Jump launches, landings, projectile hits, and collectible bounces.
    - **Animation:** Anticipation crouches, fast travel arcs, and elastic landings that give rigid shapes physical weight.
    - **AI video prompt:** Calling for subtle elastic compression on landing and vertical stretch on takeoff in stylized or playful motion sequences.
  - **Example phrasing:** "Add squash and stretch when the character lands from a jump, briefly compressing vertically on impact before springing back to idle."

- **Secondary motion**
  - **Symptom it fixes:** Only the main thing moves.
  - **What it is:** Supporting follow-through, overlap, or reactive movement in attached or neighboring elements driven by the primary action, adding richness without distracting from the main move.
  - **Where it applies:**
    - **UI:** An icon inside a sliding card settling a beat later, a shadow expanding as a card lifts, or adjacent items nudging gently during drag reorder.
    - **Game:** Capes, hair, antennas, weapon straps, and foliage brushing aside or settling a few frames after the player stops.
    - **Animation:** Clothing folds, hair swings, and trailing limbs continuing briefly after the torso reaches its target pose.
    - **AI video prompt:** Describing trailing reactions such as a coat hem sweeping around, hair settling, or loose papers lifting as the subject turns.
  - **Example phrasing:** "Add secondary motion to the notification bell inside the toast so the clapper swings and settles a beat after the banner slides in."

- **Procedural wind**
  - **Symptom it fixes:** The scene feels frozen.
  - **What it is:** Continuous, noise-driven directional sway and gusts computed algorithmically across lightweight elements so idle environments feel alive without hand-keyed loops.
  - **Where it applies:**
    - **UI:** Gentle organic drift on ambient hero backgrounds, illustrated empty-state foliage, or subtle decorative ribbons.
    - **Game:** Shader-driven sway on grass, trees, banners, cables, and clouds modulated by wind direction and gust strength.
    - **Animation:** Algorithmic wave or turbulence modifiers driving foliage, flags, or hair strands across held shots.
    - **AI video prompt:** Specifying a steady directional breeze with occasional gusts rippling tall grass, loose fabric, and tree branches across the frame.
  - **Example phrasing:** "Drive the background flags and tall grass with procedural wind using layered noise so idle screens feel alive instead of paused."

- **Hit stop**
  - **Symptom it fixes:** Hits feel weak.
  - **What it is:** See [**Hitstop** in `domain-vocabulary`](../domain-vocabulary/SKILL.md#game-feel) for the canonical definition and engineering checks (timing scale, scaled game time, audio/UI coherence, and input buffering). Not redefined here so both skills stay in sync.
  - **Where it applies:**
    - **UI:** A barely perceptible 1 to 2 frame hold at the contact peak of a high-emphasis snap, stamp, or physics collision in playful widgets.
    - **Game:** Heavy melee strikes, parries, critical hits, and hard collisions (apply the checks under **Hitstop** in `domain-vocabulary`).
    - **Animation:** Holding the contact pose for 2 to 4 frames at impact before releasing into recoil and follow-through.
    - **AI video prompt:** Asking for a brief, punchy beat of stillness at the exact moment of impact right before the shockwave and recoil unfold.
  - **Example phrasing:** "Add a brief hit stop at the moment the heavy strike connects so the blow lands with weight before the knockback starts."

### Lighting and effects

- **Rim lighting**
  - **Symptom it fixes:** The subject gets lost in the background.
  - **What it is:** A tight backlight or highlight grazing the outer contour of a subject to carve crisp visual separation from a dark or busy backdrop.
  - **Where it applies:**
    - **UI:** Subtle 1 px top-or-edge specular highlights on dark-mode cards, floating popovers, and avatars over rich backgrounds.
    - **Game:** Fresnel edge highlights on characters, pickups, and enemies in dim or cluttered arenas.
    - **Animation:** Focused edge-light strokes outlining a character's silhouette against deep shadow or textured environments.
    - **AI video prompt:** Specifying crisp warm or cool rim lighting tracing the subject's hair and shoulders against a darker background.
  - **Example phrasing:** "Add subtle cool rim lighting along the dark-mode card's top and left edges so it separates cleanly from the canvas."

- **Volumetric light**
  - **Symptom it fixes:** The light feels empty.
  - **What it is:** Visible light scattering through dust, mist, haze, or smoke, turning illumination into tangible beams, shafts, or cones with spatial volume.
  - **Where it applies:**
    - **UI:** Soft directional spotlight cones or diffused radial light shafts behind product showcases and dark hero sections.
    - **Game:** Sunbeams through canopy gaps, dusty interior window shafts, flashlight beams, and foggy streetlamps.
    - **Animation:** Translucent angled light shafts crossing interiors, alleyways, or backlit stage entrances.
    - **AI video prompt:** Describing visible shafts of morning sunlight or stage beams cutting through light haze and floating dust motes.
  - **Example phrasing:** "Add soft volumetric light shafts angling down through the upper windows so the room feels deep and atmospheric."

- **Particle systems**
  - **Symptom it fixes:** Actions feel empty.
  - **What it is:** Spawning, updating, and fading many small sprites or shapes (sparks, dust, droplets, confetti, embers) with varied velocity, gravity, and lifetime to punctuate events or enrich ambient space.
  - **Where it applies:**
    - **UI:** Short, restrained burst feedback on milestone completions, subtle spark trails on drag actions, or faint ambient dust on dark hero canvases.
    - **Game:** Footstep dust puffs, blade sparks, splash droplets, smoke plumes, and pickup bursts.
    - **Animation:** Impact debris, drifting embers, falling snow, or trailing motion motes synced to key beats.
    - **AI video prompt:** Naming concrete micro-particles triggered by the move, such as fine gravel kicking up on a skid or sparks spraying from steel on steel.
  - **Example phrasing:** "Trigger a tight particle system of small dust puffs under the character's heels on landing, fading out within 300 ms."

- **Bloom**
  - **Symptom it fixes:** Lights look like flat paint.
  - **What it is:** A soft optical glow halo bleeding outward from pixels above a brightness threshold, mimicking how lenses and eyes scatter intense light sources and specular highlights.
  - **Where it applies:**
    - **UI:** Restrained multi-layer glow halos around active status LEDs, focus indicators, or luminous accents on dark surfaces.
    - **Game:** Thresholded post-processing bloom on energy beams, magic effects, headlights, neon signage, and bright metal speculars.
    - **Animation:** Soft additive glow passes around practical lamps, screens, and bright reflections so emitters radiate onto nearby surfaces.
    - **AI video prompt:** Calling for gentle optical bloom around practical lamps, neon signs, and bright reflections while keeping midtones crisp and unwashed.
  - **Example phrasing:** "Apply thresholded bloom only to the emissive cyan core and specular highlights so the indicator glows without hazing surrounding text."
