# Getting started

Documentation for product v0.0.2.15 at [exact source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Browser-only route

Open the [project ideas](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md) and [feature index](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/INDEX.md), inspect one ID and follow its declared relationship. Success: identify a recorded idea and linked feature, with their lifecycle and implementation states. No local installation is needed. The project catalog is older than the portable starter; do not infer package compatibility from its index.

## Optional local route

Obtain a trusted checkout of product commit a7b46c2889551ce8558526ecbed7e13d43c97f04; Python 3 must already be available. Start at its repository root, then run:

```sh
cd packages/provenistem
python tools/library.py check --expect-empty
```

Expected exit 0 for the blank starter. Use plain check for populated roots; never delete host records to make the empty check pass. To explore a fictional catalog, follow the [isolated walkthrough](../examples/README.md). For actual adoption, follow [adoption](ADOPTION.md).
