---
name: animate
description: Design and prototype moving visualisations of product concepts, interface interactions, and illustrative motion. Apply proactively when movement helps explain a concept or when the user requests animation, choreography, or a moving product preview. Covers motion sequencing, artwork preparation, and replayable proofs; use ordinary design workflows for static layouts and diagrams.
---

# Animate

Turn a product idea into motion the user can inspect in context. Passive means automatically considered when relevant, not background execution. Follow the current task's authority: a concept or preview request does not authorize changes to a live product.

## Define the movement

- Identify the trigger, starting state, moving elements, sequence, and final destination. Preserve the user's chosen product, artwork direction, camera angle, and approved interactions.
- Explain what each movement communicates. Give proposed durations and overlaps when they help review; keep them distinct from measurements.
- Resolve an unfinished ending with a concrete proposal. Keep confirmation, navigation, counters, cancellation, and other product behavior faithful to the existing flow unless changing them is part of the request.
- For natural movement, use real references when biological or physical accuracy matters. Translate structure and opening/growth direction into observable stages; distinguish a time-compressed interpretation from literal real-time growth.

## Choose artwork and implementation together

- Establish how the artwork will deform before promising the result. A flat picture supports movement, scaling, fading, or masked reveals; unfolding and articulated growth need suitable layers, key poses, meshes, or prepared frames.
- Reuse supplied assets and established visual styles. For an illustrated look, use appropriate drawn artwork or image generation when available, then prepare the parts needed for motion. Match texture, silhouette, and detail to the agreed references.
- Choose the least complex approach that achieves the motion: CSS or native browser animation for simple transitions; SVG for paths and vector forms; a timeline library for coordinated sequences; canvas or 3D when their capabilities materially help.
- Keep illustrative motion separate from product logic so the same sequence can be reused in a simulation and the real application. Respect the target's packaging requirements, including locally bundled extension code and assets.

## Make a reviewable proof

- Prefer a working in-chat motion preview when available. Read the available visualization skill before authoring an inline preview. A static storyboard can establish key states, but label it as static and do not present it as a tested animation.
- Show the movement on the actual component or a faithful mockup, with enough surrounding interface to judge size, spacing, text visibility, and hierarchy. Fit the demonstration and its controls within the intended viewing area.
- Provide replay; add pause or stage inspection when the sequence warrants it. Keep replay deterministic enough for comparison, including a stable seed when using randomized movement. Use looping only when it serves the concept.
- When remembering preview state, prevent echoed state updates from restarting or cancelling active playback.
- For illustrations, prove the difficult movement on a representative part before multiplying detail. Avoid generating many speculative variants when one focused proof answers the design question.
- When the user isolates a disputed segment, show that segment with a stable endpoint and hold later motion aside. Preserve approved artwork and actual display scale while diagnosing the transition; a functional playback pass is separate from visual acceptance.

## Keep motion usable

- Prepare assets before the interaction. Favor transforms and opacity for routine movement; confine expensive blur, glow, masks, or distortion to the smallest useful area and duration. Verify performance rather than promising instant loading or smoothness from a library choice.
- Keep text and essential controls readable and operable throughout. Provide a reduced-motion equivalent that communicates the same result.
- Handle replay, repeated clicks, interruption, and cleanup without duplicate effects or accidental repeated product actions. Do not make decoration introduce an extra mandatory wait.

## Check and deliver

- When testing is requested or needed, use the requested Chat preview or Chrome route first. Switch to another route only after two unsuccessful attempts on the first route, unless the user gives different instructions.
- Inspect the beginning, hardest transition, final state, and replay. Check clipping, layering, readable controls, and whether the final state matches the proposed outcome. Test the real target when runtime performance is part of the claim.
- For Cognoscene, always apply Vision at completion: judge the actual full composition at normal speed against the brief, then inspect critical frames. A working timeline, emitted particles or passing code checks do not establish the intended visual impression. Report any inability to inspect real playback; do not label it visually verified.
- State whether the result is a concept, a working preview, or an implemented product change, and report what was actually checked. Keep proposed timings and behavior separate from verified facts.
