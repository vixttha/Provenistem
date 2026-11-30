# Engineering assurance

Documentation for product v0.0.2.16 at [exact source](https://github.com/vixttha/Provenistem/tree/7f16b16415fcc3620106c18eaac1b3e47211569b). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Evidence matrix

| Claim | Existing evidence / reproduction route |
| --- | --- |
| v0.0.2.16 integrated | [PR #49](https://github.com/vixttha/Provenistem/pull/49), [snapshot](https://github.com/vixttha/Provenistem/tree/7f16b16415fcc3620106c18eaac1b3e47211569b), [issue #48](https://github.com/vixttha/Provenistem/issues/48) |
| Ubuntu and Windows post-merge product checks | [Portable CI](https://github.com/vixttha/Provenistem/actions/runs/46355882217), [engineering laws](https://github.com/vixttha/Provenistem/actions/runs/46355882299) |
| 214 portable and 214 copied methods per OS; 52 criteria | [Recorded feature evidence](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/records/FEAT-000023.json); not newly executed here |
| README example | [Synthetic replay](../examples/README.md), [exact-candidate Ubuntu/Windows replay](https://github.com/vixttha/Provenistem/actions/runs/46368730227) |
| Clean consumer copy | [Consumer replay](../examples/README.md#clean-consumer-replay), [exact-candidate Ubuntu/Windows replay](https://github.com/vixttha/Provenistem/actions/runs/46368730227) |

The two current product workflows succeeded at the accepted .16 source. The canonical feature record reports 214 original and 214 copied portable methods per operating system (428 combined), 52 version-specific criteria, and 17 additive methods over .15. The 23/26/33 profiles are unchanged. There are nine optional helper actions; history adds up to 32 ordered observations. The canonical catalog has 23 features, 15 recorded as verified; 17 historical product snapshots are development checkpoints, not releases. Recorded counts are source evidence, not independent certification. The accepted CodeRabbit resource advisory concerns aggregate bounds being enforced after loading the next catalog; logical resource limits are not strict peak memory or isolation. No guarantee for untested platforms, all future hosts, security compliance or certification. Manual use has no Python dependency; the optional helpers are standard-library Python. The exact README v0.0.5 candidate at `958c101e914486764ae33659c55ff4d7ba46c12e` passed the ordinary README workflow on Ubuntu and Windows ([run #8](https://github.com/vixttha/Provenistem/actions/runs/46368730227)); the replay used the accepted .16 product and versioned example scripts. Product source qualification is separate from documentation checks. Preserve exact receipts; use public-safe redacted diagnostics only.

Documentation acceptance retains AC-24 as conditional: local desktop and narrow homepage previews were reviewed, but live GitHub rendering and rendered review of all supporting pages remain unverified. This publication layout is separate from the accepted README archive; its own integration checks are recorded on the publication review, not inferred from run #8. The [acceptance and errata receipt](https://github.com/vixttha/Provenistem/blob/86eefcf9dc0637af7e6c290823e800f933ef0de3/evidence/v0.0.5/README.md) preserves the exact archive and limitations.
