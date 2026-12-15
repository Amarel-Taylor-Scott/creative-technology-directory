# Creative technology directory

**247 projects · 17 sections · 15 December 2026**

Find a tool by the job it needs to do. Each entry has a current repository link, a pinned source revision, a reason to look and a first experiment. The collection includes 231 tools, frameworks and skill collections and 16 directories that lead to further work.

[All sections](browse/index.md) · [Seven production trials](workflows.md) · [CSV](data/projects.csv) · [Machine-readable registry](data/registry.jsonl) · [Run a search](#run-a-search)

| Start from a problem | Investigate |
|---|---|
| The scene looks good in the editor and misses its frame budget in play. | [Web 3D](browse/web-3d.md), [Games](browse/games.md), [Simulation](browse/simulation.md) |
| A model changes shape at export or darkens in another renderer. | [Geometry](browse/geometry.md), [Exchange](browse/exchange.md), [Pipeline](browse/pipeline.md) |
| A character slides, or skin, fur and cloth look identical under light. | [Animation](browse/animation.md), [Surface](browse/surface.md), [Art](browse/art.md) |
| The dialogue competes with the score or the close-up misses the joke. | [Sound](browse/sound.md), [Cinema](browse/cinema.md), [Design and narrative](browse/design-narrative.md) |
| A scene needs a real location, unusual technique or unfamiliar engine. | [Data and place](browse/data-place.md), [Source lists](browse/source-lists.md), [Discovery guide](https://github.com/Amarel-Taylor-Scott/threejs-studio-atlas/blob/main/guide/discovery.md) |
| Another agent keeps changing a finished asset. | [Rules and provenance](browse/rules-provenance.md), [Tools and checks](browse/tools-checks.md), [Skills](browse/skills.md) |

## Run a search

Python 3.10+ is sufficient. No setup or network is needed for the saved snapshot.

```sh
python3 tools/search.py "foot skate"
python3 tools/search.py "speech" --section Sound
python3 tools/search.py "three" --spdx MIT --json
python3 tools/build.py --check
```

The search tool prints the trial, project URL and licence flag. The generator checks names, revision hashes, duplicate IDs, category collisions, recovery of generated pages and CSV bytes. Regenerate derived files after an intentional review with `python3 tools/build.py`.

## What was checked

GitHub's repository metadata was queried by project name. Each included project resolved to a public repository with a distinct numerical ID and a default-branch commit at the time of the check. A fork can be a useful alternative and remains separately labelled. Two entries were archived. Sixty-two had an absent or unclassified licence field. Topics, stars, licence classification, recent activity and successful downloads cannot establish fitness, distribution rights or production performance. Read the upstream terms at the pinned revision. Code, training data, weights, audio, sample scenes and third-party art may have different conditions. A mirror can be stale.

The directory deliberately includes commercially licensed, restricted, archived and research-only references. **It is a discovery index.** All exercises are suggestions except where a linked experiment supplies results. No third-party source trees, credentials, private messages, game assets or models are bundled. Public READMEs change. The directory links record an observed document identifier separately from the project head.

## Related private projects

- [Three.js Studio Atlas](https://github.com/Amarel-Taylor-Scott/threejs-studio-atlas) connects the broader research catalogue with examples and source directories.
- [Three.js Scene Lab](https://github.com/Amarel-Taylor-Scott/threejs-scene-lab) contains reproducible tests, measurements and failed examples.
- [Game Asset Ontology](https://github.com/Amarel-Taylor-Scott/game-asset-ontology) separates editable relationships, sealed implementations and review decisions.
- [Creative Production Skills](https://github.com/Amarel-Taylor-Scott/creative-production-skills) supplies small, scoped operating instructions and a reusable research prompt.
