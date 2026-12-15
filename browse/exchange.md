# Exchange

[All sections](index.md) · [Workflows](../workflows.md) · [CSV](../data/projects.csv)

Each link opens the project. **Pin** opens the default branch at the checked revision. The exercises are proposals. Archived projects can still serve as references. Review terms for code, media and model files separately.

## Specification · glTF

[KhronosGroup/glTF](https://github.com/KhronosGroup/glTF) · [Pin 5fee7982](https://github.com/KhronosGroup/glTF/tree/5fee79829eb718a9a62c5913de82ef0b02f81f05) · review terms

Definitions for meshes, scene nodes, materials, animation and extensions. Compare a single sample asset with the normative accessor rules.

## Examples · glTF-Sample-Assets

[KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) · [Pin 6927e3f7](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2) · review terms

Reference models and tests for glTF features. Check the individual asset licence and isolate one expected feature.

## Validation · glTF-Validator

[KhronosGroup/glTF-Validator](https://github.com/KhronosGroup/glTF-Validator) · [Pin 40a561da](https://github.com/KhronosGroup/glTF-Validator/tree/40a561dad1bfaee4f1adbcb3d0fb0718fdf6b200) · Apache-2.0

Validation of file structure and glTF requirements. Run before and after each optimization and retain both reports.

## Authoring bridge · glTF-Blender-IO

[KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) · [Pin 18ed65a9](https://github.com/KhronosGroup/glTF-Blender-IO/tree/18ed65a97898dd0d45f31ffca26513cf3460c2a6) · Apache-2.0

The glTF importer and exporter used with Blender. Inspect morphs, custom attributes and rest-pose transforms on round trip.

## Pipeline · glTF-Transform

[donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) · [Pin c5cfdeb0](https://github.com/donmccurdy/glTF-Transform/tree/c5cfdeb0d57162b4d920104d2e8c203331f2810b) · MIT

Command-line and programmatic transforms of glTF content. Compare original positions, channels and texture references after processing.

## Mesh packing · meshoptimizer

[zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) · [Pin 67a14bf4](https://github.com/zeux/meshoptimizer/tree/67a14bf4845963b35b67f857234ab3baf62260d9) · MIT

Index and vertex optimization, simplification and compression. Carry a source-face remap when reordering topology.

## Compression · draco

[google/draco](https://github.com/google/draco) · [Pin d6c1acf3](https://github.com/google/draco/tree/d6c1acf366a9c8745e6f1e96d94c2ddcad279e21) · Apache-2.0

Compression of geometry and mesh attributes. Compare decode time, byte savings and actual per-vertex error.

## Texture packing · KTX-Software

[KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) · [Pin c14121fa](https://github.com/KhronosGroup/KTX-Software/tree/c14121faf4293446d3a97ec67510486b600427b3) · review terms

Tools for KTX2 and GPU texture distribution. Test physical device transcode, alpha and normal-map error.

## Scene composition · OpenUSD

[PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) · [Pin ab07024a](https://github.com/PixarAnimationStudios/OpenUSD/tree/ab07024aeea89536be6a150ec7464fa73aaf27a2) · review terms

Layer composition, references and scene opinions in a large production. Edit a material override in one shot without changing the base asset.

## Import · assimp

[assimp/assimp](https://github.com/assimp/assimp) · [Pin d53fbb91](https://github.com/assimp/assimp/tree/d53fbb91bcaba0f11bb2fed98bd48209c5505ea4) · review terms

A shared importer for many 3D file types. Verify coordinate, unit and animation conversion on every source format.

## CAD and BIM · IfcOpenShell

[IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) · [Pin 42b39afb](https://github.com/IfcOpenShell/IfcOpenShell/tree/42b39afb543fa83231400132416d62cdf4f0ac0a) · LGPL-3.0

Reading and processing IFC geometry, semantics and properties. Compare hierarchical room IDs with rendered components.

## Retiming · BlenderAlembicToVAT

[momentchan/BlenderAlembicToVAT](https://github.com/momentchan/BlenderAlembicToVAT) · [Pin d8bf99cb](https://github.com/momentchan/BlenderAlembicToVAT/tree/d8bf99cb1569f0c256d6077744fffe0c57cf3665) · review terms

A vertex animation texture route from a baked animation cache. Check consistent vertex order, frame count and boundary interpolation.

## Materials · MaterialX

[AcademySoftwareFoundation/MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) · [Pin 0cea7c65](https://github.com/AcademySoftwareFoundation/MaterialX/tree/0cea7c652bf29b85401724e179c798a15dfa7389) · Apache-2.0

Interchange for materials, shading nodes and texture links. Render the same approved swatch in both receiving tools.

## Colour · OpenColorIO

[AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) · [Pin 056325d8](https://github.com/AcademySoftwareFoundation/OpenColorIO/tree/056325d88424627381572baa039c297ec9411de3) · BSD-3-Clause

Colour transforms and named working spaces. Check reference greys and highlights before any creative grade.

## HDR · openexr

[AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) · [Pin 5b271107](https://github.com/AcademySoftwareFoundation/openexr/tree/5b271107cece5d77e7166c758fc2b6b23982af2b) · BSD-3-Clause

High dynamic range and multichannel image exchange. Verify channel names, alpha interpretation and scene-linear values.

## Time · OpenTimelineIO

[AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) · [Pin fc952d17](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/tree/fc952d1749909d79824249453f9e65fa505562af) · Apache-2.0

Timeline interchange for editorial decisions and clip references. Round-trip a cut with a dissolve and a nonzero source offset.
