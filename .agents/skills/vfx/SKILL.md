---
name: vfx
description: Design and layer visual effects and enhancements for moving product previews, interface transitions and illustrative motion. Apply whenever VFX are requested or used, including mist, smoke, particles, glow, ghosts, flashes and dissolves.
---

# VFX

Build the desired visual impression through coordinated shapes, materials, movement and compositing. Use alongside the animation workflow when the subject itself moves. Follow the user's current brief and task authority.

## Primary craft references

Consult the relevant guidance directly on the official sites when beginning a VFX task. Reuse sources already inspected in the current task and refresh when a claim or technique needs checking. Give the user the source for a material craft decision.

- [Riot's VFX fundamentals](https://www.riotgames.com/en/portfolio-and-reel-suggestions) identify shape, value, colour and timing, with the communicated action as the primary read.
- [Riot's visual-effects lesson](https://www.riotgames.com/en/artedu/visual-effects) discusses restraint, thematic cohesion and the relationship between an effect and its source.
- [Adobe's composition and render-order guidance](https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html) explains layer grouping, reusable compositions and the order of masks, effects and transformations.

These are craft references. Attribute adaptations to the current work and describe platform-specific render order accurately.

## Define and build the effect

- Translate the brief into a visible shape, material, brightness hierarchy, colour, movement and timing. Identify the trigger, subject, end state and handoff. Use relevant recorded preferences.
- Block the main action with simple shapes or existing artwork. Establish position, visible size, direction and overlap before adding detail.
- Describe the proposed layers back to front. For each useful layer, identify its source artwork or texture, silhouette, placement, motion, start/end, transparency, blend mode and contribution to the requested impression. Choose layers for their visible purpose.
- Make secondary effects follow the subject. Derive ghosts from its drawing and movement, mist from the disappearing surface, and rim light from its contour. Carry the same centre, scale and subject identity across handoffs.
- Distinguish discrete echoes from continuous trails. When both are requested, use delayed drawing impressions for echoes and a separately flowing, decaying trace sampled from motion or surface emission for the trail. Verify that the trail reads between and beyond the afterimages. For rotation at a fixed position, keep the subject's anchor stationary while orientation changes.
- Group related elements around shared anchors and timing. Let supporting movement overlap and decay while the primary action progresses.
- Add texture, distortion, particles, colour and glow in an order that serves readability. Explain consequential mask, transform and compositing choices in ordinary language.

## Inspect and refine

Inspect layers alone when diagnosing a defect, then judge the complete effect at normal speed in its real composition. Check whether the requested material is visible, the subject stays readable and every remnant clears at the intended time. Review reduced motion, replay and interruption as relevant.

When a masked effect repeats, tiles or loses contact with its particles, inspect the actual mask size, repeat mode, origin and coordinate registration before replacing the artwork or stack. In CSS, a small mask image can repeat at intrinsic size unless sized and constrained explicitly. Keep the disappearance surface and effect emission in the same coordinate system, then judge the corrected result before adding complexity. An implementation mask is a construction tool; its visible erasure still has to read as the requested material.

Measure performance with the full effect enabled when smoothness is part of the brief. Prepare stable assets before playback, reuse suitable soft textures and bound particle lifetimes. Profile and simplify expensive blur, distortion or excessive overdraw when needed.

When presenting the result, explain the visible changes and the construction choices that caused them. Distinguish the proposed effect, implemented preview, observed playback and founder acceptance. Keep editable settings aligned with the actual layers and motion.
