# Forward checkpoint evidence — v0.0.2.17 through v0.0.2.23

Seven exact product snapshot maps generated with pinned Graphify v0.0.8 and unchanged Veraphify v0.0.9. Source graph, receipt and archive pins are durable. These are selected feature-evidence maps, not exhaustive source graphs or proof that all mapped tests ran. The .23 source is also the current production at collection time. The original .16 production and comprehensive graphs remain distinct immutable historical scopes.

| Version | Source | Nodes | Edges | Features | Lookups | Files |
|---|---|---:|---:|---:|---:|---|
| v0.0.2.17 | `92d5add8a141110afe0ff89ba8523667b184b549` | 87 | 149 | 16 | 15 | [graph](v0.0.2.17/graph.json) · [receipt](v0.0.2.17/receipt.json) · [pin](v0.0.2.17/pin.json) |
| v0.0.2.18 | `df25599b9aa6c836f87eb5eda1ffe399b4875230` | 92 | 158 | 17 | 16 | [graph](v0.0.2.18/graph.json) · [receipt](v0.0.2.18/receipt.json) · [pin](v0.0.2.18/pin.json) |
| v0.0.2.19 | `ea787f0fd8f763fd8a2feb2181bbee363802c74a` | 97 | 167 | 18 | 17 | [graph](v0.0.2.19/graph.json) · [receipt](v0.0.2.19/receipt.json) · [pin](v0.0.2.19/pin.json) |
| v0.0.2.20 | `5a34c56647466a446c5eda7efed8a97fecf262c3` | 102 | 176 | 19 | 18 | [graph](v0.0.2.20/graph.json) · [receipt](v0.0.2.20/receipt.json) · [pin](v0.0.2.20/pin.json) |
| v0.0.2.21 | `e3cafd47dc4c9299096f71fd8d9a3eaeae4b3159` | 108 | 186 | 20 | 19 | [graph](v0.0.2.21/graph.json) · [receipt](v0.0.2.21/receipt.json) · [pin](v0.0.2.21/pin.json) |
| v0.0.2.22 | `fa6179318342df28f21c87bd8364ebdb246053b7` | 114 | 197 | 21 | 20 | [graph](v0.0.2.22/graph.json) · [receipt](v0.0.2.22/receipt.json) · [pin](v0.0.2.22/pin.json) |
| v0.0.2.23 | `1b19e2b6f64cd93134a82fb0d599c450e9e62abf` | 134 | 235 | 24 | 23 | [graph](v0.0.2.23/graph.json) · [receipt](v0.0.2.23/receipt.json) · [pin](v0.0.2.23/pin.json) |

Collection: [run 46923263779](https://github.com/vixttha/Provenistem/actions/runs/46923263779), all three jobs passed; artifact 15630776355, ZIP SHA-256 `2852676cccea2ea80c13445dbdfbab4b6b9a641319352bcff7ed60b192e88cea`. Graph/receipt/pin bytes recovered from exact public collection job logs and stored without reserialization. The collection mode has been removed. Strict replay is required before canonical integration. Archive payloads remain regenerable artifacts, not permanent Git blobs.

Agent discovery: `python scripts/agent-query.py --version v0.0.2.23`. Exact lookup: append `--feature feature:interrupted-index-recovery --artifact-root PATH_TO_EXTRACTED_FORWARD_ARTIFACT`. The older `--production` and `--comprehensive` selectors still select the explicitly historical .16 production scopes. For latest production use `--version v0.0.2.23` (the exact .23 snapshot and production SHAs coincide). The new forward maps extend the selected .16 feature manifest; they are not a new comprehensive union reconciliation.
