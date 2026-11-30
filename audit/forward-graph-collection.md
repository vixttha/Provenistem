# Forward graph collection candidate

Canonical baseline: 45d0d7a7bf55650d8f71cbfbf1fec656c99c319e. Existing six manifests, graphs, receipts, and durable pins are unchanged. The installed Veraphify v0.0.9 runtime and pinned Graphify producer are unchanged.

Twelve new manifests cover v0.0.2.5–v0.0.2.16. v0.0.2.5 is a workspace-only checkpoint, not a product release. The product maps are selected evidence maps, not exhaustive code graphs or proof that every mapped test ran. Source revisions are the observed snapshot branch commits; each anchor must pass producer validation. The temporary PR-only collection gate allows unpinned output collection on this named review branch; **do not merge this candidate**. After successful collection, retain generated graph/receipt bytes and trusted pins, remove the temporary gate, and requalify strict replay before integration. No product branch or existing archive is changed.
