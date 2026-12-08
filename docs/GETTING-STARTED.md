# Getting started

Orientation for the v0.0.2.25 development candidate; [v0.0.2.24](https://github.com/vixttha/Provenistem/tree/a053962a62779a4aefe7252228043078596a0097) is the accepted production baseline. Historical .16 receipts remain valid only for their original source. This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Browser-only route

Open the [project ideas](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/INDEX.md) and [feature index](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/INDEX.md), which list plain-text IDs. Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/records/IDEA-000018.json), the originating idea. For other IDs, open the corresponding JSON file in the catalog's `ideas/records/` or `features/records/` directory; feature records list originating ideas in `idea_ids`. Success: identify a recorded idea and linked feature, with their lifecycle and implementation states. No local installation is needed. The project catalog is older than the portable starter; do not infer package compatibility from its index.

## Optional local route

Obtain a trusted checkout of the accepted product commit a053962a62779a4aefe7252228043078596a0097 or an explicitly authorized exact later source; Python 3.12 is the development qualification version. Start at its repository root, then run:

```sh
cd packages/provenistem
python -B tools/library.py check --expect-empty
```

Expected exit 0 for the blank starter. Use plain check for populated roots; never delete host records to make the empty check pass. To explore a fictional catalog, follow the [isolated walkthrough](../examples/README.md). For actual adoption, follow [adoption](ADOPTION.md).

## Branch-first browser adoption (.24)

This review candidate describes a procedure, not a distribution grant. Use only an explicitly owner-authorized exact source and destination; synthetic qualification is not permission to install in a real project.

1. Record the source repository, full commit SHA, portable package root and independently trusted SHA-256 of DISTRIBUTION-MANIFEST.json. Open the source by commit, not a moving branch. Read the manifest and choose Basic (25 files including manifest), Tools (28), or Full (35). Basic requires only the GitHub website for ordinary record use.
2. In the target repository, identify the full repository name, authorized base commit, intended dedicated branch and library root. Confirm the base branch's displayed commit matches the approved SHA. Use the branch selector or repository Branches page to create the authorized branch from that base. If the UI cannot select or verify the intended base, stop. Never use main as the destination. Confirm the selected branch and its head after creation. Do not create a second canonical library.
3. Preview every selected manifest path and its destination. Inspect existing files, parent directories, spelling and case, existing catalog markers and host instructions. If an existing path differs or its type is uncertain, stop for host-owned reconciliation; identical files need no edit. Preserve every host file, record and notice.
4. With the dedicated branch selected, use Add file / Create new file for each absent path, copying the exact source file content from its pinned raw view or using the browser upload interface when appropriate. Include empty .gitkeep files and all four legal files. Review the destination path, selected branch and diff before each commit; read back its new head and verify no unexpected changes. Do not recursively copy directories. The browser editor can normalize bytes and cannot guarantee an atomic multi-file or compare-and-swap publication. If exact raw bytes, modes or the full manifest cannot be verified through trusted readback, label the copy partial or unverified, not a qualified installation. Stop on unexpected head movement, interruption or collision; retain partial work and report the committed paths, rather than automatically deleting or retrying.
5. After the authorized blank copy is complete, choose the next unused idea and feature IDs. Open the included example templates, copy them into the corresponding records directories, fill meaningful synthetic details, and set the feature's idea_ids to the actual idea ID. Review each new record against its schema. Open both committed JSON records on the dedicated branch and follow the declared relationship. Update derived indexes only with explicit authority, or mark them stale in the handoff; canonical JSON prevails.
6. Record source SHA, manifest digest, target branch and before/after heads, planned and actual paths, preserved original files and observed outcome. No terminal or AI provider is required for the manual route. Exact-byte verification can require an independently trusted verifier; absence of that evidence is not success. Never merge the dedicated branch into main merely to adopt the library.
