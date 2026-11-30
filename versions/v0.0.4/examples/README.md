# Synthetic catalog walkthrough

This fixture demonstrates one continuous fictional example. It contains no actual host records or private discussion. The before root contains the idea; the after root contains that idea plus the proposed feature and a rationale dossier. A synthetic capture refinement is pending, and a synthetic assessment is draft. Neither represents an approved decision. The sample source files are [idea](fixtures/idea.json) and [feature](fixtures/feature.json). The helper builds disposable roots from the exact pinned starter; no actual host is modified.

## Run the ordinary walkthrough

From the README HQ checkout, with Python 3, a separately obtained exact trusted product checkout, and its package available, run:

```sh
python versions/v0.0.4/examples/check_walkthrough.py /path/to/product/packages/provenistem
```

Replace the placeholder with the actual package path. The checker validates the blank starter; copies it twice into a temporary directory; adds only synthetic records and a dossier; builds derived indexes in those disposable roots; checks both roots; obtains current catalog basis; creates a draft assessment and pending capture proposal; runs read-only relationship, prioritize, capture, search and comparison actions. All temporary copies are removed on exit. It checks JSON reports, expected search identities and counts, and hashes each input tree before and after the read-only actions. No external model, real host, or product write is involved.

## Expected results

| Action | Expected observation |
| --- | --- |
| check --expect-empty | Blank pinned starter exits 0 |
| build / check --context | Synthetic inputs and derived views validate |
| relationships --id IDEA-000001 --format json | Report contains the associated FEAT-000001 |
| prioritize --basis | Actual digest, not a placeholder |
| prioritize --format json | Draft assessment remains advisory |
| capture --format json | Current pending contextual refinement; no application |
| search --term offline --limit 1 --format json | First of two matches, next offset 1 |
| search with both expected digests and next offset | Second distinct match; no more pages |
| compare --before-root BEFORE --after-root AFTER --format json | Added feature and associated relationship effects |

For manual browsing, follow the fixture IDs and compare the two stated states. This is not mechanical fingerprint or pagination verification. The actual optional commands and formats are documented in the [pinned agent guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/LIBRARY-AGENT-GUIDE.md). Reported success from the walkthrough is separate from product acceptance. Do not run the full product regression suite on a populated host.

## Clean consumer replay

From the README HQ checkout with Python 3 and the exact trusted product checkout:

```sh
python versions/v0.0.4/examples/check_adoption.py /path/to/product/packages/provenistem
```

The disposable test copies the documented Basic, Tools and Full inventories independently of planner output, checks 23/26/33 files and byte identity, validates the optional-tool copies, and checks that planning an upgrade with a synthetic local document, record and index preserves every byte. Expected: three profile success markers and clean consumer adoption passed. This is ordinary synthetic validation, not permission to install into a real host.
