# Provenistem

Repository-native ideas and features tracking for humans and LLM agents. Preserve project ideas, connect them to features, retain decision context and inspect recorded progress across development sessions.

[Documentation](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/README.md) · [Getting started](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/GETTING-STARTED.md) · [Architecture](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ARCHITECTURE.md) · [Engineering assurance](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ENGINEERING-ASSURANCE.md)

**Stable source checkpoint: v0.0.2.29 — Repository & Ecosystem Hygiene.** [Exact qualified source](https://github.com/vixttha/Provenistem/tree/52791f795f006661749ca348c0aa27d2808d6498) · [Completion and remaining limitations](https://github.com/vixttha/Provenistem/issues/87#issuecomment-7538658277) · [Published releases](https://github.com/vixttha/Provenistem/releases). The .29 source is merged and qualified; it is not an official GitHub release.

## Choose your starting point

| I want to… | Start here |
| --- | --- |
| Browse project ideas and features | [Canonical catalog](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/README.md) |
| Try the tracker without installation | [Browser-only example](#getting-started) |
| Adopt it in my project | [Adoption guide](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ADOPTION.md) |
| Guide a coding agent | [Agent integration](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/AGENT-INTEGRATION.md) |
| Verify the accepted version | [Engineering assurance](#engineering-assurance) |

## Overview

Provenistem provides two reusable, host-owned libraries for ideas and features. Records remain with the project, rather than depending on a particular assistant, session, service or external platform. Stable identifiers, explicit relationships and recorded lifecycle states make prior work easier to discover and maintain.

The core is usable manually. Optional dependency-free Python utilities provide validation, derived indexes and structured read-only reports. Provenistem does not grant approval, schedule work, authenticate evidence or release software.

## Core capabilities

| Capability | Description |
| --- | --- |
| Records | Record ideas, features, lifecycle and testing states. |
| Context and links | Preserve rationale in optional dossiers and navigate declared links. |
| Priorities | Review explicit assessments and advisory recommendations. |
| Capture | Preflight proposed changes before any authorized edit. |
| Search | Retrieve records by literal expressions and structured filters. |
| Comparison | Inspect changes between two prepared catalogs. |
| History | Trace recorded decisions and recurring ideas across ordered observations. |
| Navigation | Inspect record pages, category membership, traceability and offline project maps using existing optional helpers. |
| Adoption | Preview a dedicated branch and exact source inventory before authorized copying; preserve host-owned records and files. |

[Explore capabilities](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/CAPABILITIES.md) and the [synthetic example](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/examples/README.md).

## Architecture

Human and agent readers work with canonical idea and feature records. Optional host-owned context and proposal inputs support the workflow; generated indexes and reports remain derived. History uses 2–32 explicitly prepared, ordered observations of the same logical catalog; no automatic Git traversal.

```text
Humans and agents
        |
        v
Ideas <--- Features
        |
        v
Derived views and reports
```

Features may reference originating ideas; ideas may reference other ideas. Neither the diagram nor a report confers write authority. See [architecture and boundaries](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ARCHITECTURE.md).

## Getting started

**[Browse an existing ideas catalog](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/ideas/INDEX.md)** — no installation or Python required. Browse the [features catalog](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/features/INDEX.md) or try a direct record example: Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/ideas/records/IDEA-000018.json), the originating idea. The older indexes display plain-text IDs; the JSON records declare the relationships. The project catalog is a separate, older dogfood workspace, not the current blank starter.

To validate a trusted, isolated checkout of the accepted product source, use Python 3.12 (the ordinary CI qualification version) from the portable package directory:

```sh
cd packages/provenistem
python -B tools/library.py check --expect-empty
```

Exit 0 indicates a valid blank starter. Do not use the empty flag on populated catalogs. [Getting started](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/GETTING-STARTED.md) explains the exact source and first result; [adoption](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ADOPTION.md) explains the Basic, Tools and Full copy profiles and non-mutating preflight.

## Documentation

| Resource | Purpose |
| --- | --- |
| [Getting started](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/GETTING-STARTED.md) | First useful result |
| [Adoption](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ADOPTION.md) | Copy, upgrade and preserve host data |
| [Architecture](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ARCHITECTURE.md) | Canonical model and boundaries |
| [Capabilities](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/CAPABILITIES.md) | Supported operations and examples |
| [Agent integration](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/AGENT-INTEGRATION.md) | Discovery, context and authority |
| [Technical reference](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/TECHNICAL-REFERENCE.md) | Schemas, formats and commands |
| [Engineering assurance](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ENGINEERING-ASSURANCE.md) | Evidence and compatibility |
| [Development](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/DEVELOPMENT.md) | Source layout and routine checks |

## Engineering assurance

The exact .29 production source passed ordinary public GitHub-hosted Ubuntu and Windows qualification: [portable validation](https://github.com/vixttha/Provenistem/actions/runs/48215661241) and [engineering laws](https://github.com/vixttha/Provenistem/actions/runs/48215661242). Both operating systems ran 373 inherited regression methods twice (expected skips: Ubuntu 4, Windows 1), 23 lifecycle tests, 11 populated-adopter tests and 12 synthetic branch-first rehearsals. [Veraphify independent replay](https://github.com/vixttha/Provenistem/actions/runs/48215973415) also passed. The results do not establish independent external human or agent adoption. Branch protection enforcement is unavailable and historical residual issues remain tracked. Development is maintenance-only: reproduced defects, security, compatibility, documentation and genuine adopter needs.

[Verification and compatibility details](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ENGINEERING-ASSURANCE.md)

## Project lifecycle

[Portable product source](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/packages/provenistem/README.md) · [Final maturation status](https://github.com/vixttha/Provenistem/issues/87) · [Accepted .28 baseline](https://github.com/vixttha/Provenistem/tree/v0.0.2.28) · [Version history](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/VERSION-HISTORY.md) · [Ideas and future work](https://github.com/vixttha/Provenistem/blob/Provenistem/catalog/ideas/INDEX.md) · [Issue reporting](https://github.com/vixttha/Provenistem/issues)

Consult the linked .29 completion record for exact production and independent workspace status; .28 remains the historical accepted baseline. A checkpoint does not itself establish release membership; consult [GitHub Releases](https://github.com/vixttha/Provenistem/releases) for published releases. Future ideas are not implemented capabilities. For issue reports, include the selected revision, operating system, command and redacted diagnostics; do not share sensitive records.

## Licensing

For the .21 rights-holder-approved licensing terms retained by the .29 checkpoint, see [primary PolyForm Strict](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/LICENSE), [preserved MIT notice](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/MIT-LICENSE.md), and [scope and supplemental permission](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/PROVENISTEM-NOTICE.md). Previous MIT grants and the existing restricted module's scope survive. The terms govern separately authorized exact distributions; no review checkout, merge or release by itself authorizes adoption.

## Engineering ecosystem

[Owner-approved six architectural laws](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/ENGINEERING-LAWS.md) apply to this product. Standalone operation and owner authority remain unchanged. The product has no mandatory coordination-tool dependency.

## Agent capability discovery — v1

<!-- agent-capability:v1
{"schema_version":1,"id":"provenistem","branch":"Provenistem","entrypoint":"README.md","scope":"Ideas and features; owner decisions and progress","required_ecosystem_tools":[],"authority":"owner","discovery":"read-only","versioning":"independent"}
-->

A compatible agent may enumerate the target repository's branch refs, resolve this branch to a commit, and read its entry point at that exact commit. Read-only discovery confers no execution, write, integration or release authority. If this branch or marker is absent, the tool is absent or legacy/unverified; continue independently. Check the target's own instructions and owner scope before any action. The marker describes a capability, not a required registry or package version.

Installation convention: human or agent selects a reviewed exact source SHA, checks the dedicated target branch and collisions, follows this product's own installation guide, and records source/target SHA and preserved product state. Never merge a template workspace wholesale into product source. Existing installations require explicit reviewed upgrades; preserve local records and prior receipts. Optional evidence links do not authorize writes. No mandatory coordinator or other ecosystem tool.

**Discovery orientation:** The canonical branch-root README identifies the project catalog and links the exact integrated portable source and matching guide. The embedded older package is historical, not a current distribution. Verify the actual branch and entrypoint at its exact revision; absent or contradictory metadata is UNVERIFIED. A copied package marker is package-relative, not a declaration about the enclosing host's branches. See [agent integration](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/AGENT-INTEGRATION.md).

## Adoption readiness review

The .29 production snapshot is the accepted stable source; it consolidates repository and ecosystem orientation without adding capabilities. Start with the portable [human quickstart](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/packages/provenistem/README.md#human-quickstart) or [agent quickstart](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart). Genuine browser-only human and fresh-session agent witnesses remain optional follow-up evidence. The canonical catalog branch is for project records; its historical package subtree is not the current distribution source. Start with [getting started](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/GETTING-STARTED.md) or [adoption](https://github.com/vixttha/Provenistem/blob/52791f795f006661749ca348c0aa27d2808d6498/docs/ADOPTION.md).
