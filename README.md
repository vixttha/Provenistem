# Veraphify for Provenistem

## Latest integrated product checkpoint

[Provenistem v0.0.2.32 — official stable release](https://github.com/vixttha/Provenistem/releases/tag/v0.0.2.32) is the active, maintenance-only product. Exact published source and permanent snapshot: `9e0308b01b1276869eeb3021b748da3677ff4ce5`; [production CI](https://github.com/vixttha/Provenistem/actions/runs/48261438048) and [publication](https://github.com/vixttha/Provenistem/actions/runs/48264290464) passed. The matching [portable package](https://github.com/vixttha/Provenistem/tree/9e0308b01b1276869eeb3021b748da3677ff4ce5/packages/provenistem) and [manifest](https://github.com/vixttha/Provenistem/blob/9e0308b01b1276869eeb3021b748da3677ff4ce5/packages/provenistem/DISTRIBUTION-MANIFEST.json) are the current tool source. [Final handoff and return point — Issue #97](https://github.com/vixttha/Provenistem/issues/97). Active feature development is retired; no .33 planned. Earlier pins and embedded starter files below are historical, not current installation sources. No historical evidence or catalog records are relabeled.

## Current checkpoint routing

The owner-designated v0.0.2.30 documentation refresh is tracked in [PR #90](https://github.com/vixttha/Provenistem/pull/90). The .29 evidence map below remains pinned to the exact .29 source and is not a .30 map or .30 test witness. Consult #90 for actual .30 qualification and integration. No graph is relabeled, no new Veraphify run or coverage is asserted, and no product dependency is introduced.

## Historical .29 product integration orientation

[Provenistem v0.0.2.29](https://github.com/vixttha/Provenistem/tree/52791f795f006661749ca348c0aa27d2808d6498) is the integrated product source from [PR #88](https://github.com/vixttha/Provenistem/pull/88) and [PR #89](https://github.com/vixttha/Provenistem/pull/89). Its exact tree qualified on Ubuntu and Windows before integration; [production validation](https://github.com/vixttha/Provenistem/actions/runs/48215661241) is the authoritative production run status. [v0.0.2.28](https://github.com/vixttha/Provenistem/tree/e3586df8c15bf9788cb171911ece3232ffddf393) is preserved historical source. Existing `current-023` graph partitions remain pinned to .23; they are not .24/.25/.26/.27/.28/.29 maps or proof of current source coverage. The separate [current-029 map](current-029/README.md) uses the exact final merged .29 source; its strict replay status is recorded in [Issue #87](https://github.com/vixttha/Provenistem/issues/87). It remains optional evidence, not a runtime dependency or product integration gate. No graph, runtime, historical archive or pin has been overwritten by this orientation.

This branch holds Provenistem's Veraphify workspace. Its Graphify manifests
link selected capabilities to documentation, implementation, and test
definitions at the exact version commits.

[Complete graph index](graphs/README.md): 25 historical checkpoints (24 product snapshots plus the workspace-only .5 checkpoint), including the seven [forward maps](forward/README.md), and preserved .16 production scopes. [Agent query guide](AGENT-QUERY.md).

The [public GitHub workflow](.github/workflows/veraphify.yml) builds each map
twice, verifies it with Graphify MCP, imports it into Veraphify, and checks the
exact source and digest. It looks up the index generator in each version to
prove that each archive resolves its own implementation line. The run artifact
includes the graphs, receipts, archives, lookup results, and SHA-256 sums.

## Public runner evidence

[GitHub Actions run 44975292608, attempt 1](https://github.com/vixttha/Provenistem/actions/runs/44975292608/attempts/1)
built the two graphs on public Ubuntu at workspace commit
`82df517172d1a8b05e4b3f16dbefd346f7f25934`. The four checked-in graph and
receipt files match the SHA-256 values recorded by that job.

[Archive artifact 14735525837](https://github.com/vixttha/Provenistem/actions/runs/44975292608/artifacts/14735525837)
includes the two Veraphify archives and lookup results. GitHub recorded ZIP
SHA-256 `1e1d49666859282dfcced58e4ad98f249a4754435e506d7aea3669a24a6b108d`.
The repeatable workflow can recreate those archive entries from their source pins.

## Sources

- [Veraphify v0.0.9 preview](https://github.com/vixttha/Veraphify/tree/ed5650085e33cf142a37de695757a4df999a7cf3)
  and the [tested standalone CLI bundle](https://github.com/vixttha/Version-Issues-Hub/tree/6c5d22c1f11a4952d4a79d800b946f4f8d76d778).
  The preview CLI and its runtime files are copied from that bundle.
- [Pinned Graphify producer](https://github.com/vixttha/Blender-Agent-Refinement-Toolkit/tree/6af3c2025be3f51e02dca4e4502088c526aae6d1/versions/v0.0.8)
  with its hash-locked dependencies. Graph edges to tests identify test definitions.
- [Branch-local Provenistem starter](provenistem/INSTALLATION.md) and the
  [project's own catalog](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/README.md).

Veraphify's [MIT license](LICENSE) and the imported Lydite [license](lib/LYDITE-LICENSE)
apply to their respective files.

## Issue #22 — canonical workspace migration

The former lowercase `veraphify` ref is no longer present. Its historical commit
`574baa77833e00ef1b23b7b768c7abdbfece8a2e` remains an ancestor of this workspace.
Use the canonical `Veraphify` branch; this workspace never merges into product main.

Forward checkpoint manifests: [v0.0.2.1](manifests/v0.0.2.1.json),
[v0.0.2.2](manifests/v0.0.2.2.json), [v0.0.2.3](manifests/v0.0.2.3.json),
[v0.0.2.4](manifests/v0.0.2.4.json). These are selected source-evidence maps,
not exhaustive code graphs or proof that every mapped test ran; changed-in
anchors locate source, not a chronological diff.

The [durable pins](archive-pins.json) preserve graph, receipt, archive SHA-256,
source revision and index implementation location. Original historical pins
come from [run 44975416836](https://github.com/vixttha/Provenistem/actions/runs/44975416836/attempts/1),
not from the new replay. The producer runs on pinned Linux dependencies; fresh
Ubuntu and Windows jobs replay the generated archive without installing Graphify
or cloning product source. Temporary CI artifact bytes can be reconstructed
from the pinned inputs; replay does not imply indefinite artifact retention.

[Runtime verification](scripts/verify-runtime.py) compares all five local
runtime/license files against the approved upstream and the exact VIB bundle.
The only adaptations are the CLI's relocated inspect-evidence import and
the relocated handoff-profile import. No upstream upgrade or runtime logic
change is included.

Forward map and pin collection: [run 46005296719, attempt 1](https://github.com/vixttha/Provenistem/actions/runs/46005296719/attempts/1), workspace head `604aed43107752fc1a9d96f75a5ddc1824b08038`. All new graph/receipt bytes are checked in; the strict workflow re-derives and compares them, and verifies archive pins in separate Ubuntu and Windows replay jobs. Archive payloads remain regenerable CI outputs, not permanent Git blobs.

## Historical .16 production graph

The separate historical .16 production revision is [1d61ae6](https://github.com/vixttha/Provenistem/commit/1d61ae65da663ed9958ea400549aefecd1b19c3e), with README v0.0.5. The historical .23 product snapshot is mapped in [forward/v0.0.2.23](forward/v0.0.2.23/graph.json). Its earlier historical graph and pins are immutable; the production graph and its separate archive pin are in [production/](production/). Collection evidence: [run 46454061067](https://github.com/vixttha/Provenistem/actions/runs/46454061067). Final strict replay and agent query checks are required by the workflow. Archive payloads remain regenerable CI artifacts, not committed payloads.

## Historical .23 production capability union

[Full reconciliation and partitioned evidence](current-023/README.md) covers 40 historical/production evidence identities, including one workspace-only exclusion. Earlier archive scopes remain historical.
