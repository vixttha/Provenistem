# Getting started

For the authoritative checkpoint and production status, see the [product overview](../README.md) and [version history](VERSION-HISTORY.md). Historical evidence remains pinned to its original source. This guide is an orientation layer; the linked product contracts remain authoritative.

## Browser-only route

Open the [project ideas](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/INDEX.md) and [feature index](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/INDEX.md), which list plain-text IDs. Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/records/IDEA-000018.json), the originating idea. For other IDs, open the corresponding JSON file in the catalog's `ideas/records/` or `features/records/` directory; feature records list originating ideas in `idea_ids`. Success: identify a recorded idea and linked feature, with their lifecycle and implementation states. No local installation is needed. The project catalog is older than the portable starter; do not infer package compatibility from its index.

## Optional local route

Select the current accepted production source using the [status receipt](../README.md) and [version history](VERSION-HISTORY.md), then obtain the explicitly authorized exact checkout; .28 is the accepted starting baseline for .29; select the .29 snapshot after acceptance. Earlier source pins remain historical. Python 3.12 is the development qualification version. Start at its repository root, then run:

```sh
cd packages/provenistem
python -B tools/library.py check --expect-empty
```

Expected exit 0 for the blank starter. Use plain check for populated roots; never delete host records to make the empty check pass. To explore a fictional catalog, follow the [isolated walkthrough](../examples/README.md). For actual adoption, follow [adoption](ADOPTION.md).

## Branch-first browser adoption (.24)

The procedure introduced in .24 is maintained in the portable [adoption guide](../packages/provenistem/docs/ADOPTION.md#branch-first-browser-adoption-24). Use its current matching authorized source, not a historic pin. Start at the [human quickstart](../packages/provenistem/README.md#human-quickstart) or [agent quickstart](../packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart). Basic needs no Python. Existing synthetic evidence is not a genuine browser-user adoption witness.
