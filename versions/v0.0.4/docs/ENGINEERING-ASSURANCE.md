# Engineering assurance

Documentation for product v0.0.2.15 at [exact source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Evidence matrix

| Claim | Existing evidence / reproduction route |
| --- | --- |
| v0.0.2.15 integrated | [PR #47](https://github.com/vixttha/Provenistem/pull/47), [snapshot](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04), [issue #46](https://github.com/vixttha/Provenistem/issues/46) |
| Ubuntu and Windows post-merge product checks | [Portable CI](https://github.com/vixttha/Provenistem/actions/runs/46347036029), [engineering laws](https://github.com/vixttha/Provenistem/actions/runs/46347036170) |
| 197 portable and 197 copied methods per OS; 44 criteria | [Recorded feature evidence](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/records/FEAT-000022.json); not newly executed here |
| README example | [Synthetic replay](../examples/README.md), exact-candidate ordinary run to be recorded |
| Clean consumer copy | [Consumer replay](../examples/README.md#clean-consumer-replay), exact-candidate ordinary run to be recorded |

The four prior product job conclusions were observed successful. Recorded counts are source evidence, not independent certification. No guarantee for untested platforms, all future hosts, security compliance or certification. Manual use has no Python dependency; the optional helpers are standard-library Python. No product regression suite rerun is required for this documentation-only candidate. [Verification scope](../VERIFICATION.md) separates candidate checks from product evidence. Preserve exact receipts; use public-safe redacted diagnostics only.
