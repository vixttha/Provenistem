# CI lifecycle integrity (v0.0.2.8 candidate)

Owner-approved design: historical licensing verification is independently reproducible and runs only on explicit request. No license terms, portable package files, historical evidence or adopter state change here. The original acceptance is [issue #8](https://github.com/vixttha/Provenistem/issues/8#issuecomment-7229567373).

## Historical lane

From Actions on the default branch, select **Historical licensing replay v0.0.2.7**, then **Run workflow**. The workflow must be on the default branch to expose its manual entry point. Alternatively, a user with suitable repository permissions may run:
`gh workflow run licensing-candidate-review.yml --ref main`.

The dispatched workflow checks out only `ce5f2d77c3f553d702718e27de82cd9e3ea3a178` (tree `b3631b8cade61a802d0c0d8c9180b141e5a07c11`). It executes the original verifier, temporary dirty-baseline rejection, 97 historical tests and 97 copied-package tests per platform. It records the dispatch SHA separately from the replay SHA. No push, PR, schedule or chained workflow triggers historical replay. A manually requested qualification of this migration may use an isolated temporary proof workflow, not an enduring automatic trigger.

For independent replay on a compatible authorized Git/Python 3.12 environment, clone the public repository into a disposable directory and checkout the full historical SHA. Set PYTHONDONTWRITEBYTECODE=1 and PYTHONUTF8=1. Run from that checkout:

```sh
git rev-parse HEAD
python licensing/v0.0.2.7/verify_operative.py
cd packages/provenistem
python -m unittest discover -s tests -v
python ../../audit/verify_adoption_copy.py
```

The original workflow at the frozen SHA also contains the dirty-baseline negative test; reproduce it only in a disposable checkout, and restore the bytes before checking cleanliness. The frozen verifier fetches exact recorded Git commits; missing objects or unavailable tools fail replay. Hosted runner images and Python patch versions may change; record the actual runtime, runner, source SHA, run and attempt. This is source-reproducible evidence, not proof of a bit-identical execution environment or legal title.

## Prior active-lane baseline — .21 (historical)

`validate.yml` runs on pushes to main, pull requests to main and manual current validation. Before portable imports it runs `python audit/verify_current_licensing.py` and the independent lifecycle tests, then the existing blank, regression and copied/populated package checks. The current verifier checks Git modes/blob identity and working-tree bytes for the new primary and namespaced Strict text, preserved MIT notices, common scope notice and existing restricted module, plus frozen archive trees and working inventories. It does not invoke the historical verifier or fix the ordinary package file count. Changes to ordinary files are validated by the current product tests. Active CI also runs `python audit/verify_legacy_upgrade.py`: it fetches only the exact MIT input commit `4b57d194e8f79351dd41a548e7c0a574c97ecb94` (portable tree `de00e24ff22ba563262859064f3634d54bab2d89`), reconstructs the 30-file historical input in a disposable host, and runs the current planner and catalog tools. It seeds populated golden index bytes derived from the pinned MIT renderer and example records, then runs current catalog checks without rebuilding those indexes. It checks read-only preflight (including directory inventory, entry types, modes and bytes), explicit fixture-only updates, byte-identical legacy records/indexes and historical MIT notice relocated only in a disposable fixture to MIT-LICENSE.md, added notices, host notice conflicts and missing/wrong input rejection. The lifecycle test requires the exact unconditional executable upgrade step in the active workflow, not a commented command. It does not execute the historical verifier or constrain the current package to a historical inventory. The simulated copy is a test, not a real installer or authority to distribute.

The protected inventory is `ci-lifecycle-policy.json`; the original v0.0.2.7 anchor and new .21 finalization archive are preserved. Any modification of this policy, verifier, workflow, protected notice/module or historical material requires independent comparison with the last accepted policy and explicit owner review; do not simply repin to make CI green. A candidate can modify its own checks, so CI alone is not an authorization mechanism. No release, distribution, commercial clearance or new restricted scope follows from passing CI. New ordinary files are not automatically restricted. Preserve historical MIT rights and all previous receipts.

The active verifier also tests the exact .20 portable input at `5a34c56647466a446c5eda7efed8a97fecf262c3` (tree `da9b1b4e6ebb2f9cd1aebf32f2bad253ac9c82d3`), local legal conflicts, repeat preflight and the independent 24/27/34 consumer replay. Neither fixture migration is real adoption or distribution. The .21 notice records rights-holder-approved terms for separately authorized distributions. Qualification and integration do not authorize distribution or adopter upgrades.

## Qualification

Issue [#32](https://github.com/vixttha/Provenistem/issues/32) records regression-first proof and exact candidate evidence. Before merge verify the byte-identical portable tree and historical archive, unchanged main/catalog/VIB and snapshots, and exact candidate checks and independent review. After separately authorized merge, check actual main public CI, ensure the historical lane did not automatically run, explicitly dispatch the manual workflow, verify its historical source and both runner results, then create the version snapshot. No v0.0.3 or release authorization.

## .22 distribution integrity (PROV-PDI-022 r1)

The existing ordinary workflow independently checks the exact committed 35-file portable inventory and canonical manifest before product imports using `python audit/verify_distribution_manifest.py`. It compares committed Git blob bytes with the working tree, rejects extra or wrong-type entries and verifies all 34 payload sizes and SHA-256 digests without importing the portable planner. The verifier also emits a canonical manifest to stdout with `--emit` for a finalized clean payload; review source differences before recording a new manifest. The manifest itself is not hashed inside itself. Bind its exact SHA-256 and source revision in the external Head acceptance receipt. No source authenticity or distribution authority follows from consistency checks.

The exact .21 portable input (`e3cafd47dc4c9299096f71fd8d9a3eaeae4b3159`, tree `d355da49098dff14c4241fea78510b5c1239000c`) is also reconstructed in a disposable fixture. Its matching old planner verifies historical 24/27/34 selection, while the new planner refuses the old source without a manifest. The old planner can omit the new manifest when run against the new source; this unsupported combination is documented and must never be used to copy. The fixture verifies current manifest addition, legal bytes, existing host records/indexes, local manifest conflicts and repeated plans. Current independent consumer replay uses exact 25/28/35 inventories. The .7 and .21 archives, legal files and historical fixture inputs are unchanged. Portable preflight uses the existing one-way import allowlist; directory-name enumeration can be eager under Python 3.12. File hashing is bounded and streaming, not a guarantee of bounded directory-enumeration memory or hostile-filesystem isolation. No actual adopter installation or permission to distribute is asserted.

## .23 Engineering Hardening & Compatibility (PROV-EHC-023 r1)

The ordinary workflow is unchanged. The current manifest verifier identifies v0.0.2.23 and binds all 34 exact payload bytes; the independent consumer replay remains unchanged. The .22 historical input is pinned to fa6179318342df28f21c87bd8364ebdb246053b7 (portable tree a4c4c3b61fb20498fd6b092868a1c6057f1fed1f). The compatibility verifier reconstructs its exact 35 files, tests matching historical planner selection and both directions of .22/.23 mismatch, then explicitly migrates only known upstream bytes in a synthetic populated host. Local customization, unrelated host content, records, indexes and notices must remain intact. Earlier historical fixtures remain required.

The core and adoption preflight uses lexical ancestor checks and incremental local enumeration with the approved D09/TC16 narrow scandir exception; other integration restrictions remain unchanged. Core input budget is 128 MiB across schemas and records, 64 KiB per schema/record, 10,000 entries per section and 16 MiB per index. Comparison chunks are 64 KiB; the existing manifest/payload budgets remain unchanged. These limits do not claim exact RSS bounds, atomic filesystem isolation or crash-safe multi-index transactions. Ordinary Ubuntu/Windows evidence, including a real Windows junction test, must be reviewed on the exact candidate and preview. Negative-control receipts remain in issue #66. VIB allocation is intentionally deferred per upstream #119. No release, install or merge authority follows from qualification.
