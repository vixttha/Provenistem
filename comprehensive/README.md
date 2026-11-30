# Comprehensive production evidence reconciliation

Source: [1d61ae6](https://github.com/vixttha/Provenistem/commit/1d61ae65da663ed9958ea400549aefecd1b19c3e) (Provenistem v0.0.2.16, README v0.0.5). This is an additive third archive scope, not a new product version or replacement for an earlier graph. The 18 historical maps and original production map remain unchanged. The historical ID union contains 29 identities; two production-only identities bring the total to 31, of which one is workspace-only. All 30 production identities have current source and regression-definition anchors.

| Classification | Count | Meaning |
|---|---:|---|
| Retained | 16 | Latest historical referenced source bytes unchanged |
| Changed | 12 | Latest historical referenced source bytes or anchors changed; not proof of changed behavior |
| New production evidence | 2 | Already present in original production map; no earlier historical ID |
| Outside production | 1 | Workspace replay remains separately verified |
| Removed | 0 | No removal established by this reconciliation |
| Unmapped | 0 | Every in-scope feature has current evidence anchors |

[Full reconciliation](reconciliation.json) records per-feature historical membership, all resolved exact anchors with line and SHA-256, unavailable/ambiguous historical anchors, and selected graph counts. The pinned producer supports at most 12 references per relation per feature. 169 test-definition associations were resolved; 138 are selected into the graph and 31 additional associations remain in the reconciliation ledger. Association counts are not unique test-method counts or execution results. Graph scope is complete relative to the recovered ID union, not exhaustive AST/code dependency or all-test coverage.

[Graph](graph.json) · [Receipt](receipt.json) · [Manifest](manifest.json) · [Archive pin](pin.json)

Collection: [public run 46458893628](https://github.com/vixttha/Provenistem/actions/runs/46458893628). Strict committed-byte reconstruction and separate Ubuntu/Windows replay are required by the workflow. Query with `python scripts/agent-query.py --comprehensive --query integrity` or `--comprehensive --feature feature:decimal-identity --artifact-root EVIDENCE`. The separate archive root is `EVIDENCE/comprehensive/archive`. The producer and Veraphify runtime remain unchanged.
