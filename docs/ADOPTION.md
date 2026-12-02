# Adoption and upgrade

Historical orientation for product v0.0.2.16; the copy inventory below describes the .23 manifest-bound review revision. Historical source at [exact source](https://github.com/vixttha/Provenistem/tree/7f16b16415fcc3620106c18eaac1b3e47211569b). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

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
python tools/adopter.py "HOST_LIBRARY_ROOT" --profile basic
```

Select tools or full explicitly as required. The planner is read-only; NEW_DESTINATION lists ADD, existing paths can be SAME, KEEP_HOST, REVIEW_LOCAL_DIFFERENCE or CONFLICT_DIRECTORY. Exit 1 requires local reconciliation; exit 2 blocks. No action is authorization to overwrite or merge. Host records, indexes, context, assessments and proposals are not migrated by ordinary adoption. Inspect local differences and retain custom schemas; do not run source regressions on populated hosts. The [disposable consumer replay](../examples/README.md#clean-consumer-replay) tests profiles separately, not a real host installation.

The four-file legal bundle is unchanged. The .23 and historical .22 manifest-bound inventories are 25/28/35, not authorization to distribute; .21's historical inventories are 24/27/34. Verify the manifest against an independently trusted exact source digest when available. Earlier .16 inventories remain historical. Preserve exact MIT notice bytes and resolve all local licensing differences before any approved upgrade.

### v0.0.2.23 review candidate — engineering hardening

The matching planner checks lexical ancestors and managed file types before reading selected source payloads or host schemas. Stable symlinks, junctions, unsupported reparse points, hard-linked managed files and non-regular managed files are refused. Missing safe destinations retain ADD planning; ordinary leaf directory conflicts and existing host records/indexes retain their existing actions. File comparison uses size-first checks and at most 64 KiB per read; size-mismatched host content is not opened for comparison (the separate namespace check can inspect a bounded host schema). The current core validator limits individual schemas and records to 64 KiB, combined schema/record input to 128 MiB, record entries to 10,000 per section (including placeholders), JSON nesting to 96, and each index to 16 MiB. Both index outputs and prior backups must fit before staging; existing best-effort rollback remains. Local enumeration is incremental, using only the approved narrow scandir import. Manifest limits remain 64 KiB, 8 MiB per payload and 32 MiB selected payload, with exact 25/28/35 profiles. Oversized or unsafe inputs fail rather than being truncated. These are logical byte limits and stable-filesystem preflight, not atomic protection against concurrent changes or exact process-memory guarantees. Historical .22 and .23 planners require matching source manifests. Prior rights, host-owned data and the prohibition on automatic installation remain unchanged. No review candidate authorizes distribution or upgrading a real adopter.
