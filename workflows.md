# Seven production trials

A useful comparison starts with the same task and a failure you can measure. For each trial keep a small fixture, the exact input and runtime versions, camera and output settings, elapsed time, peak memory, artefacts and a statement of what changed. Use one machine and the same power mode when comparing runtimes. Report first use separately from repeated runs.

## 1. The morning crossing

Begin with an authored timetable. Export a static scene and sampled rigid transforms. Let [Three.js](https://github.com/mrdoob/three.js), [Babylon.js](https://github.com/BabylonJS/Babylon.js) or [PlayCanvas](https://github.com/playcanvas/engine) consume the same positions, indices, camera and timing. Check handedness, winding, light direction and colour space before timing. Report exact buffer size, render dimensions, draw submissions, frame time distribution and visual discrepancies. A neutral pass isolates submission cost. A second pass can compare the authoring work behind a native material, collision listener and game UI. Those answer different questions.

**Decide from the target.** A freely directed camera and fully custom passes favour direct renderer control. Editing a playable level with built-in systems can justify an engine with more integration. Keep the neutral interchange even if one renderer wins on a particular device.

## 2. A wheel in the foreground

Choose one part that appears in both a wide and a close-up. Try [Sculta](https://github.com/wrong-nebula/sculta) for a scripted solid, [CadQuery](https://github.com/CadQuery/cadquery) for a constrained part or [Blender](https://www.blender.org/) for sculpting and retopology. Require unit scale, normal orientation, shell closure, a named pivot and open holes. Check the [glTF](https://github.com/KhronosGroup/glTF) file with [Khronos tooling](https://github.com/KhronosGroup/glTF-Validator), then point actual rays through all the openings.

[Measured example and the initial error](https://github.com/Amarel-Taylor-Scott/threejs-scene-lab#experiment-01--a-station-wheel) · [Geometry](browse/geometry.md) · [Exchange](browse/exchange.md)

## 3. A performer who stops on a mark

Start from the [Three.js walk example](https://threejs.org/examples/#webgl_animation_walk). Use an original skeleton and a set of licensed or original clips. Put visible markers at the heels and toes. Keep a fixed time step for simulation and a separate display clock. Save contact windows and compare world-space displacement during support. Test a transition, a turn, a pause and a seek. Rotate the camera behind the character to reveal errors concealed by the front view. Compare [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) for native use or [three-vrm](https://github.com/pixiv/three-vrm) for compatible humanoids.

## 4. The same brass in three lights

Block the form before adding wear. Record units, UV sets and texel density. Compare at grazing incidence under a neutral studio, warm window and overcast exterior. Take one image with base colour alone, one with the normal and roughness maps, and a final material pass. Test whether the same scratch aligns with the bevel through a camera move and after compression. Read [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX), [OpenPBR](https://github.com/AcademySoftwareFoundation/OpenPBR) and [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) for different aspects of this exchange.

## 5. A spoken joke on a phone

Write a setup, an interruption, a held reaction and a payoff. Use a voice you have permission to use. Keep clean dialogue, effects, room tone and music separate. Feed exact word times to the mouth and captions. Compare a pure envelope with a cue-based mouth using [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync). Render a portrait composition with subtitle-safe space. Run an audio-only comprehension pass with no script and a muted visual pass. Check the encoded file again after loudness normalization.

[Speech and mixing](browse/sound.md) · [Timed video](browse/cinema.md) · [The camera visibility test](https://github.com/Amarel-Taylor-Scott/threejs-scene-lab/tree/main/framing)

## 6. A reproducible growing world

Pin the random seed, noise function revision, style sheet and scale. Try [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) for terrain fields, [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) for tile adjacency, [ez-tree](https://github.com/dgreenheck/ez-tree) for trees and [Recast](https://github.com/recastnavigation/recastnavigation) for traversal. Give each asset its own seed derived from its stable ID. Adding a bush should preserve the rest of the forest. Save the seed and smallest failing region for any blocked crossing.

## 7. Several workers, one approved asset

Use a typed [graph](https://github.com/Amarel-Taylor-Scott/game-asset-ontology) for scene ownership and references. Capture a known-good component, its public ports, evidence, file digests and dependencies. Have read-only checks share one snapshot and write individual reports. Sort the reports by rule, path and stable entity ID. Reject conflicts before a single writer applies a candidate on a copy. Recheck impacted dependants and compare the serial and parallel reports. A digest can detect edits. Approval still needs a trusted reviewer and an independently protected reference.

[Validation](browse/tools-checks.md) · [Provenance](browse/rules-provenance.md) · [Reusable task guides](https://github.com/Amarel-Taylor-Scott/creative-production-skills)
