# Provenistem

Repository-native ideas and features tracking for humans and LLM agents. Preserve project ideas, connect them to features, retain decision context and inspect recorded progress across development sessions.

[Documentation](docs/README.md) · [Getting started](docs/GETTING-STARTED.md) · [Architecture](docs/ARCHITECTURE.md) · [Engineering assurance](docs/ENGINEERING-ASSURANCE.md)

**Final maturation version:** v0.0.2.29 — Repository & Ecosystem Hygiene. See [Issue #87](https://github.com/vixttha/Provenistem/issues/87) for exact acceptance and production status. The [v0.0.2.29 snapshot](https://github.com/vixttha/Provenistem/tree/v0.0.2.29) identifies the stable version once accepted; the [qualified .28 baseline](https://github.com/vixttha/Provenistem/tree/e3586df8c15bf9788cb171911ece3232ffddf393) remains available. A checkpoint is not a published release.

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

[Explore capabilities](docs/CAPABILITIES.md) and the [synthetic example](examples/README.md).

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

Features may reference originating ideas; ideas may reference other ideas. Neither the diagram nor a report confers write authority. See [architecture and boundaries](docs/ARCHITECTURE.md).

## Getting started

**[Browse an existing ideas catalog](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/INDEX.md)** — no installation or Python required. Browse the [features catalog](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/INDEX.md) or try a direct record example: Open [FEAT-000023](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/features/records/FEAT-000023.json) and follow its `idea_ids` value to [IDEA-000018](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/records/IDEA-000018.json), the originating idea. The older indexes display plain-text IDs; the JSON records declare the relationships. The project catalog is a separate, older dogfood workspace, not the current blank starter.

To validate a trusted, isolated checkout of the accepted product source, use Python 3.12 (the ordinary CI qualification version) from the portable package directory:

```sh
cd packages/provenistem
python tools/library.py check --expect-empty
```

Exit 0 indicates a valid blank starter. Do not use the empty flag on populated catalogs. [Getting started](docs/GETTING-STARTED.md) explains the exact source and first result; [adoption](docs/ADOPTION.md) explains the Basic, Tools and Full copy profiles and non-mutating preflight.

## Documentation

| Resource | Purpose |
| --- | --- |
| [Getting started](docs/GETTING-STARTED.md) | First useful result |
| [Adoption](docs/ADOPTION.md) | Copy, upgrade and preserve host data |
| [Architecture](docs/ARCHITECTURE.md) | Canonical model and boundaries |
| [Capabilities](docs/CAPABILITIES.md) | Supported operations and examples |
| [Agent integration](docs/AGENT-INTEGRATION.md) | Discovery, context and authority |
| [Technical reference](docs/TECHNICAL-REFERENCE.md) | Schemas, formats and commands |
| [Engineering assurance](docs/ENGINEERING-ASSURANCE.md) | Evidence and compatibility |
| [Development](docs/DEVELOPMENT.md) | Source layout and routine checks |

## Engineering assurance

The .28 baseline passed [production qualification](https://github.com/vixttha/Provenistem/actions/runs/48192714189) on Ubuntu and Windows after [PR #86](https://github.com/vixttha/Provenistem/pull/86). [Completion receipt](https://github.com/vixttha/Provenistem/issues/85#issuecomment-7535515102). After .29 acceptance, development is maintenance-only: reproduced defects, security, compatibility, necessary documentation and genuine adopter needs. No scheduled feature expansion or required companion services.

[Verification and compatibility details](docs/ENGINEERING-ASSURANCE.md)

## Project lifecycle

[Portable product source](packages/provenistem/README.md) · [Final maturation status](https://github.com/vixttha/Provenistem/issues/87) · [Accepted .28 baseline](https://github.com/vixttha/Provenistem/tree/v0.0.2.28) · [Version history](docs/VERSION-HISTORY.md) · [Ideas and future work](https://github.com/vixttha/Provenistem/blob/6a15bbfc2f96511bb0aec802179dd7e589b45578/catalog/ideas/INDEX.md) · [Issue reporting](https://github.com/vixttha/Provenistem/issues)

Consult the linked .29 completion record for exact production and independent workspace status; .28 remains the historical accepted baseline. A checkpoint does not itself establish release membership; consult [GitHub Releases](https://github.com/vixttha/Provenistem/releases) for published releases. Future ideas are not implemented capabilities. For issue reports, include the selected revision, operating system, command and redacted diagnostics; do not share sensitive records.

## Licensing

For the .21 rights-holder-approved licensing terms retained by the .29 checkpoint, see [primary PolyForm Strict](LICENSE), [preserved MIT notice](MIT-LICENSE.md), and [scope and supplemental permission](PROVENISTEM-NOTICE.md). Previous MIT grants and the existing restricted module's scope survive. The terms govern separately authorized exact distributions; no review checkout, merge or release by itself authorizes adoption.

## Engineering ecosystem

[Owner-approved six architectural laws](ENGINEERING-LAWS.md) apply to this product. Standalone operation and owner authority remain unchanged. The product has no mandatory coordination-tool dependency.

## Agent capability discovery — v1

<!-- agent-capability:v1
{"schema_version":1,"id":"provenistem","branch":"Provenistem","entrypoint":"packages/provenistem/LIBRARY-AGENT-GUIDE.md","scope":"Ideas and features; owner decisions and progress","required_ecosystem_tools":[],"authority":"owner","discovery":"read-only","versioning":"independent"}
-->

A compatible agent may enumerate the target repository's branch refs, resolve this branch to a commit, and read its entry point at that exact commit. Read-only discovery confers no execution, write, integration or release authority. If this branch or marker is absent, the tool is absent or legacy/unverified; continue independently. Check the target's own instructions and owner scope before any action. The marker describes a capability, not a required registry or package version.

Installation convention: human or agent selects a reviewed exact source SHA, checks the dedicated target branch and collisions, follows this product's own installation guide, and records source/target SHA and preserved product state. Never merge a template workspace wholesale into product source. Existing installations require explicit reviewed upgrades; preserve local records and prior receipts. Optional evidence links do not authorize writes. No mandatory coordinator or other ecosystem tool.

**Discovery correction (.24 review):** The branch-relative entrypoint names the existing nested guide on the catalog branch. Its own root metadata correction remains a separately reviewed workspace change, not an installed-package upgrade or write grant. Verify the exact branch and guide blob before reading; absent or contradictory metadata is UNVERIFIED. See [agent integration](docs/AGENT-INTEGRATION.md).

## Adoption readiness review

The .28 production snapshot is the accepted starting source; .29 consolidates repository and ecosystem orientation without adding capabilities. Start with the portable [human quickstart](packages/provenistem/README.md#human-quickstart) or [agent quickstart](packages/provenistem/LIBRARY-AGENT-GUIDE.md#agent-quickstart). Genuine browser-only human and fresh-session agent witnesses remain optional follow-up evidence. The canonical catalog branch is for project records; its historical package subtree is not the current distribution source. Start with [getting started](docs/GETTING-STARTED.md) or [adoption](docs/ADOPTION.md).
