# Provenistem

**Keep your project's ideas, features and decisions together — across development sessions.**

Provenistem is a standalone, repository-native Ideas & Features tracker for humans and coding agents. It preserves the reasoning behind a project, connects ideas to implemented features, and makes recorded progress easy to recover. Records belong to your project, not an AI service.

**Product checkpoint: v0.0.2.30 — README & BNAI Documentation Refresh** · [Integration and exact qualification](https://github.com/vixttha/Provenistem/pull/90) · [Qualified .29 predecessor](https://github.com/vixttha/Provenistem/tree/52791f795f006661749ca348c0aa27d2808d6498) · [Published releases](https://github.com/vixttha/Provenistem/releases)

The owner designated this homepage refresh as product v0.0.2.30; README archive v0.0.6 and upstream README HQ versions are independent. Only documentation, matching version/manifest identity and compatibility evidence change. No new features, schema changes, automatic upgrade or official release. The .29 snapshot stays immutable.

[Browse a real example](#try-it-without-installing) · [Adopt in your project](#adopt-provenistem) · [For agents](#for-coding-agents) · [Verification](#engineering-assurance) · [BNAI branch tools](#bnai-branch-tools)

## Choose your starting point

| I want to… | Start here |
| --- | --- |
| Understand the project's ideas and features | [Project catalog](https://github.com/vixttha/Provenistem/blob/7575fca1ffd5767a420e4a8679fbd2e0e93d3f2c/catalog/README.md) |
| Record my own ideas and features | [Human quickstart](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/README.md#human-quickstart) |
| Install or upgrade a dedicated library | [Adoption](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ADOPTION.md) |
| Give a coding agent durable project context | [Agent quickstart](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart) |
| Explore commands, formats or evidence | [Documentation](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/README.md) |

## What it does

| Capability | Practical result |
| --- | --- |
| Ideas and features | Record possibilities, decisions, implementation and testing states using stable IDs. |
| Context and relationships | Preserve rationale, optional dossiers, evidence references and declared connections. |
| Search and navigation | Find records with filters, read record pages, inspect traceability and derived maps. |
| Priorities and capture | Review explicit assessments and preflight proposals before authorized edits. |
| Comparison and history | Compare catalogs and trace recorded changes through 2–32 explicitly prepared, ordered observations of one logical catalog. |
| Adoption | Preview an exact package inventory and local conflicts without modifying host records. |

Manual use needs no Python, AI provider or other BNAI product. Optional standard-library Python helpers validate records, regenerate derived indexes and produce read-only reports. Provenistem does not schedule tasks, grant approvals, authenticate evidence, automatically traverse Git history or release software. [Full capabilities](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/CAPABILITIES.md) · [Locked scope](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/docs/PRODUCT-SCOPE-LOCK.md)

## How it works

```mermaid
flowchart LR
    H[Humans and coding agents] --> I[Idea records]
    H --> F[Feature records]
    F -->|originating idea IDs| I
    I --> V[Derived indexes and reports]
    F --> V
```

Ideas and Features are canonical JSON records. Features may link to originating Ideas, Ideas may link to related Ideas, and optional context belongs to the host. Indexes and reports are derived, not independent proof or approval. [Architecture](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ARCHITECTURE.md)

## Try it without installing

**[Open a real recorded feature: FEAT-000023](https://github.com/vixttha/Provenistem/blob/7575fca1ffd5767a420e4a8679fbd2e0e93d3f2c/catalog/features/records/FEAT-000023.json)** — Historical decision intelligence and idea evolution.

1. Inspect its recorded implementation status, testing and evidence references.
2. Follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/7575fca1ffd5767a420e4a8679fbd2e0e93d3f2c/catalog/ideas/records/IDEA-000018.json), Idea decision history.
3. Compare the originating idea's recorded state with the feature's recorded state. They are separate records; a feature's tested state does not automatically change an idea or establish release status.

**Your first result:** identify why a feature exists and where its recorded implementation evidence lives. No installation required. [Browse ideas](https://github.com/vixttha/Provenistem/blob/7575fca1ffd5767a420e4a8679fbd2e0e93d3f2c/catalog/ideas/INDEX.md) · [Browse features](https://github.com/vixttha/Provenistem/blob/7575fca1ffd5767a420e4a8679fbd2e0e93d3f2c/catalog/features/INDEX.md)

The canonical project catalog contains historical data and an older workspace package, not the current blank distribution. To validate the accepted blank starter in an authorized isolated checkout of the exact authorized .30 source identified by [PR #90](https://github.com/vixttha/Provenistem/pull/90), use Python 3.12 (the ordinary CI version), starting from the repository root:

```sh
cd packages/provenistem
python -B tools/library.py check --expect-empty
```

Expected exit code: 0. For a populated library use plain `check`, never remove records to make the empty check pass. [Getting started](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/GETTING-STARTED.md) · [Synthetic walkthrough](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/examples/README.md)

## Adopt Provenistem

Select the [matching authorized portable source](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/README.md) and its [distribution manifest](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/DISTRIBUTION-MANIFEST.json). The package and project catalog are distinct. A qualified checkpoint is not an official release or blanket permission to redistribute. Use the matching .30 manifest and planner together; compatible .29 installations need not upgrade for this documentation refresh.

| Profile | Files | Use |
| --- | ---: | --- |
| Basic | 25 | Browser/manual records, schemas, templates, guides and licenses |
| Tools | 28 | Basic plus three optional Python tools |
| Full | 35 | Tools plus seven regression modules for an isolated blank test copy |

Use one dedicated permanent installation branch (for example, `Provenistem`) in the host. If already installed, keep its identity and history; compare the previous and new authorized package and preserve host records, indexes and customizations. Verify the exact source SHA and externally trusted manifest digest before copying. The matching planner is **read-only**, not an automatic updater:

```sh
python -B tools/adopter.py "HOST_LIBRARY_ROOT" --source "AUTHORIZED_SOURCE" --profile basic --expect-manifest-sha256 "EXPECTED_DIGEST"
```

Run from the selected package root, replace placeholders with actual authorized values, and select the installed profile. Review local differences before applying changes. Keep the four legal files and prior rights intact. No new permanent branch is needed for ordinary compatible upgrades. [Exact adoption procedure](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ADOPTION.md) · [Upgrade and recovery](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/docs/ADOPTION.md#when-to-keep-a-pin-or-upgrade)

## For coding agents

Read the [agent quickstart](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart), resolve the actual host branch and exact revision, and inspect applicable host instructions. Reuse existing IDs and declared relationships; separate recorded decisions, proposals and verified evidence. Perform only authorized changes, validate affected records and regenerate indexes only within scope. Agent discovery is read-only; it is not authority to write or install.

[Integration and historical context](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/AGENT-INTEGRATION.md) · [Technical reference](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/TECHNICAL-REFERENCE.md)

## Engineering assurance

The accepted .29 predecessor passed ordinary free GitHub-hosted Ubuntu and Windows qualification. These historical receipts remain exact .29 evidence; see [PR #90](https://github.com/vixttha/Provenistem/pull/90) and its actual checks for .30 qualification.

| Check | Observed evidence |
| --- | --- |
| Portable package | [Production CI](https://github.com/vixttha/Provenistem/actions/runs/48215661241): 373 inherited methods in original and copied starter per OS (Ubuntu 4 skips, Windows 1), 23 lifecycle tests, 11 populated-adopter tests and 12 branch-first rehearsals |
| Engineering laws | [Production contract](https://github.com/vixttha/Provenistem/actions/runs/48215661242) |
| Historical upgrades and host preservation | [Production compatibility replay](https://github.com/vixttha/Provenistem/actions/runs/48215661241) |
| Independent evidence-map replay | [Veraphify](https://github.com/vixttha/Provenistem/actions/runs/48215973415) |

These are exact source and synthetic fixture results, not independent external human/agent adoption, universal compatibility or live branch protection. Upgrade execution and local conflict resolution remain host-controlled. [Assurance and limits](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ENGINEERING-ASSURANCE.md) · [Final completion record](https://github.com/vixttha/Provenistem/issues/87#issuecomment-7538658277)

## Documentation and maintenance

| Guide | Purpose |
| --- | --- |
| [Getting started](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/GETTING-STARTED.md) | First result and reader routes |
| [Adoption](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ADOPTION.md) | Install, upgrade, preserve data |
| [Architecture](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ARCHITECTURE.md) · [Capabilities](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/CAPABILITIES.md) | Model, scope and supported operations |
| [Agent integration](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/AGENT-INTEGRATION.md) · [Technical reference](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/TECHNICAL-REFERENCE.md) | Agent routes, commands and formats |
| [Engineering assurance](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/ENGINEERING-ASSURANCE.md) · [Development](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/DEVELOPMENT.md) | Qualification and maintenance |

The .30 documentation checkpoint continues maintenance mode: reproduced defects, security, compatibility, necessary documentation and genuine adopter needs. [Version history](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/VERSION-HISTORY.md) · [Issue reporting](https://github.com/vixttha/Provenistem/issues). Include the exact revision, platform, command and redacted diagnostics; keep sensitive records private. Future ideas are not shipped capabilities.

### Licensing and ecosystem

See [PolyForm Strict](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/LICENSE), [preserved MIT notice](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/MIT-LICENSE.md) and [scope and supplemental permission](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/PROVENISTEM-NOTICE.md). Preserve historical grants and use only separately authorized exact distributions. No mandatory companion tools or provider; the [six architectural laws](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/ENGINEERING-LAWS.md) preserve independence and owner authority.

## BNAI branch tools

Provenistem is developed using [Branch-Native Agent Infrastructure](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure): persistent project-local workspaces with independent responsibilities. One agent uses relevant branches within the same Head → Worker → Validate → Internal Auditor → Head workflow. These workspaces are not dependencies of the portable product.

| Tool / permanent branch | Responsibility | Lifecycle |
| --- | --- | --- |
| [Provenistem](https://github.com/vixttha/Provenistem/tree/Provenistem) | Canonical ideas, features and decision context; older embedded starter is historical. | Active |
| [README HQ](https://github.com/vixttha/Provenistem/tree/readme-hq) | Permanent authoring workspace, README versions and technique combinations; current upstream guidance, standalone package not installed. | Active |
| [Veraphify](https://github.com/vixttha/Provenistem/tree/Veraphify) | Revision-bound implementation, documentation and test maps; .29 replay verified. | Active |
| [Schedule HQ](https://github.com/vixttha/Provenistem/tree/Schedule-HQ) | Preserved v0.0.0.3 scheduled-work template; disabled, no live task execution asserted. | Legacy |
| [Version Issues Hub](https://github.com/vixttha/Provenistem/tree/Version-Issues-Hub) | Historical issue-version checkpoints and handoffs; enforcement disabled, not a current development requirement. | Legacy |

For documentation work, consult the canonical catalog for actual capabilities, README HQ for design and archives, Veraphify for pinned evidence, and the legacy Schedule HQ/VIB records only when relevant to historical context. Do not activate legacy tools or treat their presence as proof of execution. Resolve each actual branch to an exact revision before relying on it; preserve independent versions, authority and history. Use [branch and version history](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/VERSION-HISTORY.md) for lifecycle evidence. [Master README design](https://github.com/vixttha/Provenistem/blob/readme-hq/versions/v0.0.6/TECHNIQUES.md).

## Agent capability discovery — v1

<!-- agent-capability:v1
{"schema_version":1,"id":"provenistem","branch":"Provenistem","entrypoint":"README.md","scope":"Ideas and features; owner decisions and progress","required_ecosystem_tools":[],"authority":"owner","discovery":"read-only","versioning":"independent"}
-->

Resolve the named branch to a full commit, then read its entrypoint there. The canonical branch root points to the historical project catalog and matching accepted portable source; its embedded older starter is not the current distribution. A package-relative marker is not a declaration about the enclosing host's branches. Missing or contradictory metadata remains unverified. Read-only discovery grants no execution, write, installation, integration or release authority. Use [agent integration](https://github.com/vixttha/Provenistem/blob/48f470b906eee21e18828707bd8e30eefee80893/docs/AGENT-INTEGRATION.md) for details.
