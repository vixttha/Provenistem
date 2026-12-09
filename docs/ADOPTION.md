# Adoption and upgrade

For the authoritative checkpoint and production status, see the [product overview](../README.md) and [version history](VERSION-HISTORY.md). Historical evidence remains pinned to its original source. This guide is an orientation layer; the linked product contracts remain authoritative.

## Copy profiles

**Authorization boundary: do not install or upgrade from a review-only source.** The copy procedure below applies only to a separately owner-authorized exact source revision with the matching complete four-file legal bundle (including MIT-LICENSE.md) and matching copy inventory. For earlier or different authorized revisions, follow that revision's own inventory and instructions; do not mix revisions or synthesize missing notices. Disposable qualification fixtures are not real adopter installations. Prior MIT rights remain unaffected.

| Profile | Blank files | Included |
| --- | --- | --- |
| Basic | 25 | Manual records, schemas, guides, templates and licenses |
| Tools | 28 | Basic and three optional helpers |
| Full | 35 | Tools and seven regression modules |

In an explicitly authorized, collision-free destination copy the matching authorized package's DISTRIBUTION-MANIFEST.json and only its listed Basic payload paths. Preserve blank record placeholders and the four legal files. For Tools add the three listed tool paths; for Full add the seven listed test paths. Never copy managed directories recursively. Basic needs no Python. Do not overwrite existing files or copy a populated catalog. See the [authoritative adoption guide](../packages/provenistem/docs/ADOPTION.md) for exact inventory and no-clobber boundaries.

## Optional preflight

From the pinned package root with Python 3, replace the quoted placeholder with the actual authorized destination:

```sh
python -B tools/adopter.py "HOST_LIBRARY_ROOT" --source "AUTHORIZED_SOURCE" --profile basic --expect-manifest-sha256 "EXPECTED_DIGEST"
```

Select tools or full explicitly as required. The planner is read-only; NEW_DESTINATION lists ADD, existing paths can be SAME, KEEP_HOST, REVIEW_LOCAL_DIFFERENCE or CONFLICT_DIRECTORY. Exit 1 requires local reconciliation; exit 2 blocks. No action is authorization to overwrite or merge. Host records, indexes, context, assessments and proposals are not migrated by ordinary adoption. Inspect local differences and retain custom schemas; do not run source regressions on populated hosts. The [disposable consumer replay](../examples/README.md#clean-consumer-replay) tests profiles separately, not a real host installation.

The four-file legal bundle is unchanged. The .23 and historical .22 manifest-bound inventories are 25/28/35, not authorization to distribute; .21's historical inventories are 24/27/34. Verify the manifest against an independently trusted exact source digest when available. Earlier .16 inventories remain historical. Preserve exact MIT notice bytes and resolve all local licensing differences before any approved upgrade.

### v0.0.2.23 review candidate — engineering hardening

The following engineering hardening originated in .23 and remains supported. The matching planner checks lexical ancestors and managed file types before reading selected source payloads or host schemas. Stable symlinks, junctions, unsupported reparse points, hard-linked managed files and non-regular managed files are refused. Missing safe destinations retain ADD planning; ordinary leaf directory conflicts and existing host records/indexes retain their existing actions. File comparison uses size-first checks and at most 64 KiB per read; size-mismatched host content is not opened for comparison (the separate namespace check can inspect a bounded host schema). The current core validator limits individual schemas and records to 64 KiB, combined schema/record input to 128 MiB, record entries to 10,000 per section (including placeholders), JSON nesting to 96, and each index to 16 MiB. Both index outputs and prior backups must fit before staging; existing best-effort rollback remains. Local enumeration is incremental, using only the approved narrow scandir import. Manifest limits remain 64 KiB, 8 MiB per payload and 32 MiB selected payload, with exact 25/28/35 profiles. Oversized or unsafe inputs fail rather than being truncated. These are logical byte limits and stable-filesystem preflight, not atomic protection against concurrent changes or exact process-memory guarantees. Historical .22 and .23 planners require matching source manifests. Prior rights, host-owned data and the prohibition on automatic installation remain unchanged. No review candidate authorizes distribution or upgrading a real adopter.

## Branch-first preflight (.24)

Use the authoritative portable [browser procedure](../packages/provenistem/docs/ADOPTION.md#branch-first-browser-adoption-24) or [agent procedure](../packages/provenistem/LIBRARY-AGENT-GUIDE.md#fresh-session-agent-adoption-24). Both preserve the exact source pin, authorized target, no-clobber preview and readback.

## Fresh-session agent adoption (.24)

Start with the [agent quickstart](../packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart). Read the task-specific adoption procedure only when installing or upgrading. For problems see [recovery](../packages/provenistem/docs/ADOPTION.md#recovery). Synthetic qualification does not establish a genuine external witness.

## Legacy catalog branches

Use the [portable legacy conversion route](../packages/provenistem/docs/ADOPTION.md#existing-permanent-branches-legacy-catalog-conversion). Preserve the actual permanent branch and records. Missing manifest or schema is not a version identity; customized indexes are host material, not disposable data.

## Publication preparation

From a clean, exact qualified source checkout, run `python -B audit/prepare_distribution.py --check`. The ordinary validation workflow runs this temporary, local-only rehearsal on Ubuntu and Windows. To retain a locally prepared set, use `python -B audit/prepare_distribution.py --output-dir NEW_DIRECTORY_OUTSIDE_CHECKOUT` with an absent directory under an existing parent. The output contains three ZIP profiles, SHA256SUMS and PREPARATION-RECEIPT.json. Verify each checksum and source commit/tree against the selected source; the receipt is technical evidence, not a signature or distribution authorization. Do not upload artifacts or publish a release without separate exact-revision authorization under the existing license scope. Preserve the four notices in every profile. The basic profile needs no Python to use; the development archive preparer needs Python and Git. Do not publish development audit files, private catalogs or full repository snapshots as the portable package.

## Historical .31 distribution

The [official v0.0.2.31 release](https://github.com/vixttha/Provenistem/releases/tag/v0.0.2.31) contains the authorized Basic, Tools and Full ZIPs, SHA256SUMS and exact preparation receipt. Download the selected asset rather than the automatic development source archive. Verify the published checksum and the matching manifest. The .32 source is a separate checkpoint; do not mix its planner or manifest with .31 files. See [actual adoption and maintenance evidence](ADOPTION-MAINTENANCE.md) for two released-package migration witnesses and the independently qualified A.R.C.H installation.

## Current official .32 distribution

Use the [official v0.0.2.32 release](https://github.com/vixttha/Provenistem/releases/tag/v0.0.2.32), exact source `9e0308b01b1276869eeb3021b748da3677ff4ce5`, manifest SHA-256 `c1a5ce5626d35bac75690944dcd61399c28aa490747bf36bd52334f75d556c84`. Its production CI and publication runner passed; the separate exact authorization supersedes pre-publication wording in the immutable package. Earlier pins and releases retain their original rights and evidence. See [final ecosystem handoff](https://github.com/vixttha/Provenistem/issues/97) for actual migration receipts and limits.
