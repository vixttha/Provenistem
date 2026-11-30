# Adoption and upgrade

Documentation for product v0.0.2.15 at [exact source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Copy profiles

| Profile | Blank files | Included |
| --- | --- | --- |
| Basic | 23 | Manual records, schemas, guides, templates and licenses |
| Tools | 26 | Basic and three optional helpers |
| Full | 33 | Tools and seven regression modules |

In an explicitly authorized, collision-free destination copy the reviewed package's README.md, LICENSE, PROVENISTEM-LICENSE.md, PROVENISTEM-NOTICE.md, LIBRARY-AGENT-GUIDE.md, ideas/, features/, docs/ and templates/. Preserve blank record placeholders. For Tools add tools/; for Full add tools/ and tests/. Basic needs no Python. Do not overwrite existing files or copy a populated catalog. See the [authoritative adoption guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/ADOPTION.md) for exact inventory and no-clobber boundaries.

## Optional preflight

From the pinned package root with Python 3, replace the quoted placeholder with the actual authorized destination:

```sh
python tools/adopter.py "HOST_LIBRARY_ROOT" --profile basic
```

Select tools or full explicitly as required. The planner is read-only; NEW_DESTINATION lists ADD, existing paths can be SAME, KEEP_HOST, REVIEW_LOCAL_DIFFERENCE or CONFLICT_DIRECTORY. Exit 1 requires local reconciliation; exit 2 blocks. No action is authorization to overwrite or merge. Host records, indexes, context, assessments and proposals are not migrated by ordinary adoption. Inspect local differences and retain custom schemas; do not run source regressions on populated hosts. The [disposable consumer replay](../examples/README.md#clean-consumer-replay) tests profiles separately, not a real host installation.
