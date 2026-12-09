# Provenistem Graphify archive index

Each version has a deterministic Graphify feature-evidence map and a Veraphify receipt. The first six historical maps and receipts are preserved unchanged. The workspace-only v0.0.2.5 checkpoint is included as a workspace snapshot, not represented as a product release.

| Version | Source commit | Graph | Receipt |
|---|---|---|---|
| v0.0.1 | `5a689fbe3d6a6b26d77709889e28e1e02de363fc` | [graph.json](./v0.0.1/graph.json) | [receipt.json](./v0.0.1/receipt.json) |
| v0.0.2 | `e36fcd6d12633395e9b573228c0797ade9e775b0` | [graph.json](./v0.0.2/graph.json) | [receipt.json](./v0.0.2/receipt.json) |
| v0.0.2.1 | `0bacde8bcc8311fd3c08be371b4e76e524f35cd7` | [graph.json](./v0.0.2.1/graph.json) | [receipt.json](./v0.0.2.1/receipt.json) |
| v0.0.2.2 | `bc7c0287ea62a72e6c5cc654fca61d1ac0c0de34` | [graph.json](./v0.0.2.2/graph.json) | [receipt.json](./v0.0.2.2/receipt.json) |
| v0.0.2.3 | `5e1a60b99dc64b8618dff1de3acb25a89490fc7d` | [graph.json](./v0.0.2.3/graph.json) | [receipt.json](./v0.0.2.3/receipt.json) |
| v0.0.2.4 | `9f321b6142d77112f3f32b9d0d31e748a47a1915` | [graph.json](./v0.0.2.4/graph.json) | [receipt.json](./v0.0.2.4/receipt.json) |
| v0.0.2.5 (workspace-only) | `45d0d7a7bf55650d8f71cbfbf1fec656c99c319e` | [graph.json](./v0.0.2.5/graph.json) | [receipt.json](./v0.0.2.5/receipt.json) |
| v0.0.2.6 | `4b57d194e8f79351dd41a548e7c0a574c97ecb94` | [graph.json](./v0.0.2.6/graph.json) | [receipt.json](./v0.0.2.6/receipt.json) |
| v0.0.2.7 | `ce5f2d77c3f553d702718e27de82cd9e3ea3a178` | [graph.json](./v0.0.2.7/graph.json) | [receipt.json](./v0.0.2.7/receipt.json) |
| v0.0.2.8 | `299b0035083246a6d6bd9f3bad866383b0f8285f` | [graph.json](./v0.0.2.8/graph.json) | [receipt.json](./v0.0.2.8/receipt.json) |
| v0.0.2.9 | `1bd7d947e3aa0ebdf5860ead9b986b49914bb7d4` | [graph.json](./v0.0.2.9/graph.json) | [receipt.json](./v0.0.2.9/receipt.json) |
| v0.0.2.10 | `465ec8272b08d1231ce04a371adbca57ee8ac08c` | [graph.json](./v0.0.2.10/graph.json) | [receipt.json](./v0.0.2.10/receipt.json) |
| v0.0.2.11 | `21816cfcdc013dfc0e6f389effd66ae3f8a49e7d` | [graph.json](./v0.0.2.11/graph.json) | [receipt.json](./v0.0.2.11/receipt.json) |
| v0.0.2.12 | `c3c5409d7543afecf932835446eb329633b13ab8` | [graph.json](./v0.0.2.12/graph.json) | [receipt.json](./v0.0.2.12/receipt.json) |
| v0.0.2.13 | `2a899e5906f5996939439768b97a1bee558e6568` | [graph.json](./v0.0.2.13/graph.json) | [receipt.json](./v0.0.2.13/receipt.json) |
| v0.0.2.14 | `ca642eb48acedb509556a0b2274a250d871ecd14` | [graph.json](./v0.0.2.14/graph.json) | [receipt.json](./v0.0.2.14/receipt.json) |
| v0.0.2.15 | `a7b46c2889551ce8558526ecbed7e13d43c97f04` | [graph.json](./v0.0.2.15/graph.json) | [receipt.json](./v0.0.2.15/receipt.json) |
| v0.0.2.16 | `7f16b16415fcc3620106c18eaac1b3e47211569b` | [graph.json](./v0.0.2.16/graph.json) | [receipt.json](./v0.0.2.16/receipt.json) |

The corresponding durable Veraphify archive digest and graph/receipt SHA-256 values are recorded in [archive-pins.json](../archive-pins.json). Rebuild and strict read-only replay are performed by the public GitHub Actions workflow.

## Separate current production snapshot

The accepted v0.0.2.16 historical graph above is unchanged. [PR #51](https://github.com/vixttha/Provenistem/pull/51) published README v0.0.5 and supporting documentation at [1d61ae6](https://github.com/vixttha/Provenistem/commit/1d61ae65da663ed9958ea400549aefecd1b19c3e) without changing any of the 33 portable package files. This additional graph is not a new product version.

| Scope | Source | Graph | Receipt | Pin |
|---|---|---|---|---|
| v0.0.2.16 production / README v0.0.5 | `1d61ae65da663ed9958ea400549aefecd1b19c3e` | [graph](../production/graph.json) | [receipt](../production/receipt.json) | [pin](../production/pin.json) |

The production map includes 111 nodes, 181 relationships, 17 selected feature nodes and 14 exact implementation lookups. It uses the same v0.0.2.16 selector with an isolated archive directory (`production/archive` inside the workflow artifact). Never overwrite the historical archive entry. [Agent access guide](../AGENT-QUERY.md).

## Comprehensive reconciled production evidence

[Expanded current-production graph and reconciliation](../comprehensive/README.md) — same production SHA, separate immutable evidence scope. It preserves the historical feature union (28 historical product IDs plus two production-only IDs), and accounts for workspace replay separately. Use the explicit `--comprehensive` agent selector. All 19 existing graph/receipt pairs remain unchanged.

## Forward checkpoints — v0.0.2.17 through v0.0.2.23

[Seven forward graphs, receipts and archive pins](../forward/README.md). Together with the eighteen original entries, this covers all 25 historical checkpoints. Current .23 production is the exact .23 snapshot. The old .16 production/comprehensive sections above are historical, not current-production selectors.

## Final .29 production reconciliation

[Current .29 partitions](../current-029/README.md) map the preserved 39 product evidence identities against exact source `52791f795f006661749ca348c0aa27d2808d6498`; the separate .23 union and all historical pins remain unchanged. Collection [48215760167](https://github.com/vixttha/Provenistem/actions/runs/48215760167); strict replay status in [#87](https://github.com/vixttha/Provenistem/issues/87).
