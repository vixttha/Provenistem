# Getting started

Documentation for product v0.0.2.16 at [exact source](https://github.com/vixttha/Provenistem/tree/7f16b16415fcc3620106c18eaac1b3e47211569b). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Browser-only route

Open the [project ideas](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/INDEX.md) and [feature index](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/INDEX.md), which list plain-text IDs. Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/records/IDEA-000018.json), the originating idea. For other IDs, open the corresponding JSON file in the catalog's `ideas/records/` or `features/records/` directory; feature records list originating ideas in `idea_ids`. Success: identify a recorded idea and linked feature, with their lifecycle and implementation states. No local installation is needed. The project catalog is older than the portable starter; do not infer package compatibility from its index.

## Optional local route

Obtain a trusted checkout of product commit 7f16b16415fcc3620106c18eaac1b3e47211569b; Python 3 must already be available. Start at its repository root, then run:

```sh
cd packages/provenistem
python tools/library.py check --expect-empty
```

Expected exit 0 for the blank starter. Use plain check for populated roots; never delete host records to make the empty check pass. To explore a fictional catalog, follow the [isolated walkthrough](../examples/README.md). For actual adoption, follow [adoption](ADOPTION.md).
