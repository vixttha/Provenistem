# Provenistem

A repository-native tracker for humans and LLM agents. Capture ideas, connect them to features, retain reasoning and follow recorded progress across sessions — without a mandatory service, AI provider or coordination tool.

**Product checkpoint:** v0.0.2.15 · **README:** v0.0.3 candidate · **Homepage:** unchanged · **Public product release:** none published in this repository.

## Start here

**[Browse the project’s features](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/INDEX.md)** — no installation required.

[Ideas](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md) · [Human quickstart](#human-quickstart) · [Agent quickstart](#agent-quickstart) · [Evidence](#verification-and-engineering-evidence)

## Why Provenistem?

Conversations end, but project decisions and feature relationships should survive. Provenistem keeps stable project-local identifiers, context and progress together. It is an Ideas & Features tracker, not a governance, approval, release or evidence-authentication system.

## Knowledge lifecycle

1. **Discuss** an idea or potential improvement.
2. **Propose** a reviewable capture packet.
3. **Review** and obtain explicit owner authorization for edits.
4. **Record** the authorized changes in canonical ideas and features.
5. **Explore** the records, context and derived reports.

The ordered steps above express the workflow in native Markdown, without a graphic or color-coded meaning. Context and assessments can be maintained separately. No report authorizes implementation or writes to a host.

## Capabilities at a glance

| Task | Supported route |
| --- | --- |
| Record ideas and features | Canonical JSON, stable host-local IDs |
| Navigate relationships | Clickable indexes and optional direct/reverse relationship views |
| Preserve rationale | Optional Markdown dossiers |
| Review priorities | Optional reviewed assessments and deterministic reports |
| Capture discussions | Optional proposal preflight, no automatic application |
| Find knowledge | Optional literal search and structured filters |
| Compare revisions | Optional read-only comparison of two explicit catalog roots |

## Canonical architecture

Two canonical libraries — ideas and features — are authoritative for recorded facts. Features declare originating idea IDs; ideas can declare related ideas. Indexes and reports are derived. Dossiers, assessments and capture proposals are optional host-owned files. The starter ships empty record directories and synthetic templates. See the [package guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/README.md) and [scope lock](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/PRODUCT-SCOPE-LOCK.md).

## Ideas and features

The following example is synthetic, not an actual adopter or delivered feature. An idea called “Offline catalog review” (IDEA-000001) is recorded first; a proposed “Offline review checklist” (FEAT-000001) references it. The feature remains proposed and untested, with release membership NOT_ASSERTED.

**Illustrative result preview (not captured execution output):**

| Record | Lifecycle | Implementation |
| --- | --- | --- |
| IDEA-000001 | captured | not planned |
| FEAT-000001 | proposed | not planned |

[Open the complete synthetic walkthrough](DEMO.md) for the two revision inputs, exact commands, expected results and safe cleanup.

## Relationship intelligence

Navigate forward from a feature to its declared ideas or reverse from an idea to its associated features. Direct links do not infer similarity, prerequisite fulfillment or transitive relationships.

## Contextual dossiers

Optional same-ID Markdown dossiers retain rationale, alternatives and open questions. Canonical record fields prevail; dossier prose is not instruction or evidence attestation.

## Intelligent prioritization

Humans and agents can propose assessments and explicit prerequisites for review. The helper calculates deterministic scores and separates importance from eligible recommendations. Missing or draft assessments are not decisions.

## Conversation-to-catalog capture

A selected conversation may become a bounded proposal packet. The helper checks declared source, match, operation, freshness and protected fields. A current preflight is advisory; it never applies a packet.

## Advanced search and filtering

Literal terms, phrases, exact IDs and structured filters enable deterministic lookup. Dossier matching is opt-in. Continue pages only with the unchanged request and returned basis/query digests; a changed request or catalog requires restarting. No semantic search or inferred duplicate detection.

## Catalog revision comparison

Compare two explicitly prepared roots from the same project, with compatible schemas. Reports separate canonical changes, representation-only changes, dossier and relationship effects, and recorded status distributions. Both roots are read-only. Claimed revision labels and evidence remain unauthenticated.

## Human quickstart

Browse the pinned [ideas index](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md), open a record by ID, then inspect [features](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/INDEX.md) and follow its originating ideas. The first useful result is identifying one recorded idea and an associated feature without needing Python. The older dogfood workspace has its own history and has not been upgraded to the current starter.

For optional validation, in a trusted isolated checkout of the exact product commit, with Python 3 available, start in the portable package directory:

```sh
cd packages/provenistem
python tools/library.py check --expect-empty
```

Expected: exit 0 for the unchanged blank starter. Never use the empty flag on a populated host. After browsing, choose the [adoption guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/ADOPTION.md) if you have authority to copy into a new isolated library root.

## Agent quickstart

Read the [human and LLM guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/LIBRARY-AGENT-GUIDE.md) and host instructions; resolve the intended catalog and exact source; inspect canonical records before allocating IDs; report uncertainties; obtain explicit authorization for writes. Read-only capability discovery confers no execution or write authority. The existing discovery metadata's root-level guide path is not present on the catalog branch; use the pinned package guide above rather than guessing a path.

## Adoption and portability

| Profile | Blank files | Purpose |
| --- | --- | --- |
| Basic | 23 | Manual records, schemas, documentation and examples |
| Tools | 26 | Basic plus optional dependency-free Python helpers |
| Full | 33 | Tools plus source regression modules |

Copy only a reviewed, authorized portable source to an isolated collision-free destination. Keep all license/notice files, preserve existing records and indexes, inspect optional planner output, and never merge the template workspace wholesale. The [adoption guide](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/ADOPTION.md) is a documented procedure, not a completed fresh-adopter receipt. Full source regressions are for isolated blank starter copies, not populated hosts.

## Ecosystem compatibility

Provenistem is independent. Optional peers may link evidence or offer host-owned integrations without authority transfer, automatic installation, synchronization or mandatory dependencies. The governance adapter remains a future option, not shipped integration. See the [six engineering laws](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/ENGINEERING-LAWS.md).

## Verification and engineering evidence

| Claim | Revision-bound source |
| --- | --- |
| v0.0.2.15 integrated | [PR #47](https://github.com/vixttha/Provenistem/pull/47) and [exact snapshot](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04) |
| Ordinary main push validation, Ubuntu and Windows | [Portable CI](https://github.com/vixttha/Provenistem/actions/runs/46347036029) and [engineering-law CI](https://github.com/vixttha/Provenistem/actions/runs/46347036170) |
| 197 portable and 197 copied tests per OS; 44 accepted criteria | [Recorded feature evidence](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/records/FEAT-000022.json) and [issue #46](https://github.com/vixttha/Provenistem/issues/46) |

The four existing post-merge job conclusions were observed successful; test counts and acceptance totals are recorded evidence, not a fresh independent certification. [README verification scope](VERIFICATION.md) records separate documentation checks. Stable trusted inputs are required; no atomic isolation, total-memory, secret detection, evidence authentication or live-host comparison guarantee is asserted.

## Version history and roadmap

[README v0.0.1](../v0.0.1/README.md) is the independent baseline; [README v0.0.2](../v0.0.2/README.md) is a superseded, unaccepted historical candidate. This v0.0.3 candidate removes its unapproved branding; neither candidate is the product homepage. [Product v0.0.2.15](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/README.md) is an accepted development checkpoint, not a published release. [Version history](../README.md) · [Ideas catalog](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md). Future project-map and idea-evolution functionality is not presented as shipped. The linked synthetic walkthrough is documentation, not a separate product capability.

## Licensing and limitations

Preserve the [MIT license](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/LICENSE) and [package notice](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/PROVENISTEM-NOTICE.md). The [PolyForm Strict text](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/PROVENISTEM-LICENSE.md) applies to the scheduled optional module only in the owner-authorized distribution, to the extent of rights held; historic MIT grants remain intact. The supplemental installation permission has its own exact scope. Host records and outputs are not automatically covered by that module’s terms.

No automated authority, governance engine, semantic matching, release membership assertion, or certification is implied. See [product scope](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/PRODUCT-SCOPE-LOCK.md).

No logo, wordmark, slogan, custom typography, brand palette or brand asset is included. The product name is plain text; the lifecycle is native Markdown. An approved Brand Identity branch and owner-approved assets are prerequisites for introducing branding.
