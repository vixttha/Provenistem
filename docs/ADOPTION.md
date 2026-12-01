# Adoption and upgrade

Historical orientation for product v0.0.2.16; the copy inventory below describes the rights-holder-approved .21 licensing-finalization revision. Historical source at [exact source](https://github.com/vixttha/Provenistem/tree/7f16b16415fcc3620106c18eaac1b3e47211569b). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Copy profiles

**Authorization boundary: do not install or upgrade from a review-only source.** The copy procedure below applies only to a separately owner-authorized exact source revision with the matching complete four-file legal bundle (including MIT-LICENSE.md) and matching copy inventory. For earlier or different authorized revisions, follow that revision's own inventory and instructions; do not mix revisions or synthesize missing notices. Disposable qualification fixtures are not real adopter installations. Prior MIT rights remain unaffected.

| Profile | Blank files | Included |
| --- | --- | --- |
| Basic | 24 | Manual records, schemas, guides, templates and licenses |
| Tools | 27 | Basic and three optional helpers |
| Full | 34 | Tools and seven regression modules |

In an explicitly authorized, collision-free destination copy the matching authorized package's README.md, LICENSE, MIT-LICENSE.md, PROVENISTEM-LICENSE.md, PROVENISTEM-NOTICE.md, LIBRARY-AGENT-GUIDE.md, ideas/, features/, docs/ and templates/. Preserve blank record placeholders. For Tools add tools/; for Full add tools/ and tests/. Basic needs no Python. Do not overwrite existing files or copy a populated catalog. See the [authoritative adoption guide](../packages/provenistem/docs/ADOPTION.md) for exact inventory and no-clobber boundaries.

## Optional preflight

From the pinned package root with Python 3, replace the quoted placeholder with the actual authorized destination:

```sh
python tools/adopter.py "HOST_LIBRARY_ROOT" --profile basic
```

Select tools or full explicitly as required. The planner is read-only; NEW_DESTINATION lists ADD, existing paths can be SAME, KEEP_HOST, REVIEW_LOCAL_DIFFERENCE or CONFLICT_DIRECTORY. Exit 1 requires local reconciliation; exit 2 blocks. No action is authorization to overwrite or merge. Host records, indexes, context, assessments and proposals are not migrated by ordinary adoption. Inspect local differences and retain custom schemas; do not run source regressions on populated hosts. The [disposable consumer replay](../examples/README.md#clean-consumer-replay) tests profiles separately, not a real host installation.

The four-file legal bundle and 24/27/34 inventories are .21 legal-finalization values, not authorization to distribute. Earlier .16 inventories remain historical. Preserve exact MIT notice bytes and resolve all local licensing differences before any approved upgrade.
