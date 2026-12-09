# Current production reconciliation — v0.0.2.29

Exact product source [52791f795f006661749ca348c0aa27d2808d6498](https://github.com/vixttha/Provenistem/tree/52791f795f006661749ca348c0aa27d2808d6498). The preserved .23 union has 39 mapped product evidence identities (30 legacy, 9 forward) and one workspace-only exclusion. Both partitions are required for the union. The reconciliation retains prior identity/status and source anchors, explicit rebindings/exclusions, and selected .24–.29 documentation/test evidence. These are graph evidence identities, not canonical Feature records or proof of executed tests.

[Ledger](reconciliation.json) · [Legacy graph](legacy/graph.json) · [Forward graph](forward/graph.json). Each has a manifest, receipt and digest/lookup pin. The collection [48215760167](https://github.com/vixttha/Provenistem/actions/runs/48215760167) generated and verified the maps, including 36 exact implementation lookups. Exact bytes are stored without reserialization, and strict replay uses the existing Veraphify v0.0.9 and pinned producer on ordinary public runners. See [#87](https://github.com/vixttha/Provenistem/issues/87) for final replay status. Historical .23 and earlier archives are untouched; archives remain regenerable workflow artifacts.

[Agent query guide](../AGENT-QUERY.md). No automatic adoption, execution or write authority.
