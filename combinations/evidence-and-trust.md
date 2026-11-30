# Option D — Evidence-first engineering reference

**41 unique active techniques.** A skeptical engineer can trace version and capability claims to exact source, canonical records and ordinary CI without confusing verification with release.

Source: [technique library](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/TECHNIQUE-MAP.md) · [product checkpoint](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). Status: proposed blueprint, structurally checked, not a rendered or executed README.

## Shared foundation (12)

Apply across header, terminology, claims, source links, license and archive labels. Check that the reader can distinguish product v0.0.2.15, README v0.0.1 and unpublished state; all factual claims are source-bound; no scope expansion.

| Technique (pinned source) | Library purpose | Library evidence |
| --- | --- | --- |
| [State the project’s purpose](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/project-purpose-statement.md) | Tell a new reader what the project does and what they can accomplish with it. | observed |
| [Audience and use cases](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/audience-and-use-cases.md) | Name the people and jobs the project serves. | unverified |
| [Project status and maturity](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/project-status-and-maturity.md) | Distinguish a preview, stable release, or archived project. | unverified |
| [Scope boundaries](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/scope-boundaries.md) | Call out material limitations or environments outside the supported scope. | unverified |
| [Independent version lines](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/independent-version-lines.md) | Name the product, README, or collection beside each version when their release lines differ. | unverified |
| [Distinguish source from the shipped product](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/distinguish-source-from-the-shipped-product.md) | Explain what readers are browsing, which product or distribution it produces, and where each set of terms applies. | unverified |
| [Clear heading hierarchy](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/clear-heading-hierarchy.md) | Organize sections in a predictable structure for visual scanning and assistive navigation. | unverified |
| [Descriptive link labels](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/descriptive-link-labels.md) | Use text that tells the reader where the link goes or what it does. | unverified |
| [Consistent terms](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/consistent-terms.md) | Use the same names for actions and objects as the code, UI, and linked instructions. | unverified |
| [License and reuse link](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/license-and-reuse-link.md) | Point to the actual terms and distinguish project assets with different terms. | unverified |
| [Permanent proof links](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/permanent-proof-links.md) | Keep verification traceable with a commit-pinned receipt and recorded run, attempt, artifact ID, and digest. | verified |
| [Draft, archive, and publication stages](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/draft-archive-and-publication-stages.md) | Keep proposed text, frozen snapshots, and the published default-branch README distinguishable. | unverified |

## Status and provenance (7)

**Placement and application:** Distinguish main, snapshot, exact candidate and no release; connect records and provenance.

**Acceptance check:** Reader can identify both version lines and which claims are directly observed versus recorded.

| Technique (pinned source) | Library purpose | Library evidence |
| --- | --- | --- |
| [Snapshot source identity](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/snapshot-source-identity.md) | Record the origin and digest of frozen README or asset bytes when exact archival identity matters. | unverified |
| [Changelog and version navigation](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/changelog-and-version-navigation.md) | Show where release history lives and which version the reader is viewing. | unverified |
| [Label the scope of compatibility evidence](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/claim-scope-labels.md) | State the version, platform, capability, and checks that support a compatibility claim. | observed |
| [Distinguish intended checks from results](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/declared-versus-observed-evidence.md) | Show which checks were planned and which actually ran, with a scoped outcome for each. | verified |
| [Combined-commit proof](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/combined-commit-proof.md) | Tie a merge-readiness claim to tests on the exact combined content. | unverified |
| [Concise comparison table](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/concise-comparison-table.md) | Present repeated choices in a table when readers need to compare the same attributes. | unverified |
| [Capabilities at a glance](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/capabilities-at-a-glance.md) | Show the few important things readers can do today. | unverified |

## Claim evidence matrix (7)

**Placement and application:** Map capability to feature ID, PR, snapshot and relevant checks; separate actual run status from acceptance claims.

**Acceptance check:** Pinned PR #47 and CI run links resolve; no new certification or test count claim without evidence.

| Technique (pinned source) | Library purpose | Library evidence |
| --- | --- | --- |
| [Map each claim to the check that can reproduce it](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/map-each-claim-to-the-check-that-can-reproduce-it.md) | Pair the claim or reported result with its command, expected outcome, and the data it produces. | unverified |
| [Developer entry point](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/developer-entry-point.md) | Link the source layout, setup, and shortest routine development check. | unverified |
| [Human guide for a structured inventory](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/human-guide-for-a-structured-inventory.md) | Pair a machine-readable manifest with an explanation of its reader-facing purpose. | unverified |
| [Offer a smoke test and a full reproduction separately](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/offer-a-smoke-test-and-a-full-reproduction-separately.md) | Use a small run to establish that setup works and a separate run to reproduce the full result. | unverified |
| [Execute the documented walkthrough](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/exact-revision-walkthrough.md) | Replay the reader’s published steps at the named revision and verify the result. | verified |
| [Turn examples into regression tests](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/turn-examples-into-regression-tests.md) | Generate test cases from examples in the maintained documentation source so changing an example also changes what gets tested. | unverified |
| [Expected output contract](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/expected-output-contract.md) | Separate stable result fields from variable example values when exact comparison matters. | unverified |

## Repeatable safe reproduction (8)

**Placement and application:** Show commands in isolated blank starter, optional consumer test, preflight and failure explanation.

**Acceptance check:** Only authorized synthetic walkthrough checks; no new CI or advanced qualification, no production data write.

| Technique (pinned source) | Library purpose | Library evidence |
| --- | --- | --- |
| [Starting directory and checkout](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/starting-directory-and-checkout.md) | State where commands begin and which revision or project root they expect. | unverified |
| [Prerequisites next to the task](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/prerequisites-next-to-the-task.md) | Name tools, versions, access, and prior setup before any commands depend on them. | unverified |
| [Write a copyable Quickstart](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/copyable-quickstart.md) | Give readers ordered commands they can paste into the supported shell. | observed |
| [Clean consumer adoption test](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/clean-consumer-adoption-test.md) | Verify documented copy-in or install steps in a fresh consumer project. | unverified |
| [Preview changes before applying them](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/preview-changes-before-applying-them.md) | When a workflow changes state and offers a preview, give the preview and apply steps distinct labels. | unverified |
| [Document what happens with concurrent writers](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/document-what-happens-with-concurrent-writers.md) | Say which shared state is protected, when writers wait or fail, and whether the behavior depends on the storage backend or deployment mode. | unverified |
| [Known limitations and workarounds](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/known-limitations-and-workarounds.md) | State a known constraint and the currently supported path around it. | unverified |
| [Separate diagnostic capture from sharing](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/separate-diagnostic-capture-from-sharing.md) | Tell readers how to capture relevant evidence, where the resulting bundle lands, and how to inspect or anonymize it before sending it through the support route. | unverified |

## Publication and maintenance (7)

**Placement and application:** Keep candidate archive distinct from homepage; link issue route and exact revision docs.

**Acceptance check:** Check links and target homepage path, narrow rendering, headings and publication status before any future authorized promotion.

| Technique (pinned source) | Library purpose | Library evidence |
| --- | --- | --- |
| [Publication-path verification](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/publication-path-verification.md) | Test links and assets from the path where the README will actually ship. | unverified |
| [Verify which README appears on the repository homepage](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/verify-which-readme-appears-on-the-repository-homepage.md) | When multiple eligible README files exist, check which one the host surfaces and publish the expected content there. | unverified |
| [Lightweight link verification](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/lightweight-link-verification.md) | Check that critical relative targets and anchors resolve at the claimed revision. | unverified |
| [Rendered review at two widths](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/rendered-review-at-two-widths.md) | Check the landing page on wide and narrow layouts for overflow or unreadable content. | unverified |
| [Send readers to docs for their installed version](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/send-readers-to-docs-for-their-installed-version.md) | Label stable and development docs links so readers can match them to the version they are using. | unverified |
| [Support and issue route](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/support-and-issue-route.md) | Tell readers where to report a bug or ask for help and what evidence to include. | unverified |
| [Turn an archived README into a handoff](https://github.com/vixttha/README-HQ/blob/88feb6971d2f49c530535f09d0defb1e9e1808bf/techniques/turn-an-archived-readme-into-a-handoff.md) | Put the maintained successor and new project name, if any, at the top of the archive. | unverified |

## Final candidate gate

Select this option explicitly, then create a revision-bound README draft and any synthetic assets. Validate actual links, examples, rendered navigation at desktop and narrow widths, accessible text, no personal data or secret exposure, scope and licensing. Record exact results and untested steps; do not publish without separate approval.
