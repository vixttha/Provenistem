# Technical reference

Documentation for product v0.0.2.15 at [exact source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Inventory and interfaces

| Location | Responsibility |
| --- | --- |
| ideas/records/ | Canonical idea JSON |
| features/records/ | Canonical feature JSON |
| ideas/ and features/ schema/v1/ | Record validation definitions |
| INDEX.md in each library | Derived navigation |
| context/ | Optional host-owned Markdown dossiers |
| prioritization/assessments.json | Optional host-owned assessment input |
| capture/proposal.json | Optional host-owned proposal input |
| tools/ | Optional Python helper modules |
| tests/ | Isolated starter regression modules |

[Idea schema](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/ideas/schema/v1/idea.schema.json) · [Feature schema](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/features/schema/v1/feature.schema.json) · [Machine-readable portability contract](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/PORTABILITY-AND-MODULE-CONTRACT.json) · [Lifecycle contract](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/LIFECYCLE.md).

## Scripting and result contracts

The [agent guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/LIBRARY-AGENT-GUIDE.md) specifies exact action flags, output shapes and exit status. JSON reports are for machine consumers; Markdown reports provide readable equivalents where supported. Valid search including no matches exits 0; catalog/path/freshness errors exit 1; invalid query arguments exit 2. Search pagination includes total_matches, returned, offset, limit, has_more and next_offset. Reuse basis.digest and query_digest.digest with --expect-basis and --expect-query on subsequent offsets; keep the original query unchanged. Compare requires explicit before and after roots; its later pages require both basis digests and comparison-request binding. Do not substitute search bindings for compare bindings.

## Integrity and concurrency

Records, schemas, optional dossiers and fingerprints are validated in stable trusted roots. Derived indexes are not canonical; check is read-only and build changes only derived indexes with authorization. Missing, unknown and inapplicable states differ. Digests do not authenticate Git labels or evidence. Symlink checks are preflights, not atomic isolation; concurrent writers or hostile inputs are not supported as a guarantee. No secret scanning or bounded total memory promise. Avoid elevated privileges and concurrent modifications; recheck exact content before any authorized edit. [Package guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/README.md).
