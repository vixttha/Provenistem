# Getting started

For the authoritative checkpoint and production status, see the [product overview](../README.md) and [version history](VERSION-HISTORY.md). Historical evidence remains pinned to its original source. This guide is an orientation layer; the linked product contracts remain authoritative.

## Browser-only route

Open the [project ideas](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/ideas/INDEX.md) and [feature index](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/features/INDEX.md), which list plain-text IDs. Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/ideas/records/IDEA-000018.json), the originating idea. For other IDs, open the corresponding JSON file in the catalog's `ideas/records/` or `features/records/` directory; feature records list originating ideas in `idea_ids`. Success: identify a recorded idea and linked feature, with their lifecycle and implementation states. No local installation is needed. The project catalog retains the older embedded starter; the exact .29 current helper independently checked a disposable copy on both public operating systems ([evidence](https://github.com/vixttha/Provenistem/actions/runs/48213596431)). No automatic migration or release claim follows.

## Optional local route

Select the current accepted production source using the [status receipt](../README.md) and [version history](VERSION-HISTORY.md), then obtain the explicitly authorized exact checkout; the [official .32 release](https://github.com/vixttha/Provenistem/releases/tag/v0.0.2.32) is the authorized stable installation source and maintenance checkpoint; consult Issue #97 for exact acceptance and adoption handoff. Existing compatible pins need not change. Earlier source pins remain historical. Python 3.12 is the development qualification version. Start at its repository root, then run:

```sh
cd packages/provenistem
python -B tools/library.py check --expect-empty
```

Expected exit 0 for the blank starter. Use plain check for populated roots; never delete host records to make the empty check pass. To explore a fictional catalog, follow the [isolated walkthrough](../examples/README.md). For actual adoption, follow [adoption](ADOPTION.md).

## Branch-first browser adoption (.24)

The procedure introduced in .24 is maintained in the portable [adoption guide](../packages/provenistem/docs/ADOPTION.md#branch-first-browser-adoption-24). Use its current matching authorized source, not a historic pin. Start at the [human quickstart](../packages/provenistem/README.md#human-quickstart) or [agent quickstart](../packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart). Basic needs no Python. Existing synthetic evidence is not a genuine browser-user adoption witness.
