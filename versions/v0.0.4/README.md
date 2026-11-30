# Provenistem

Repository-native ideas and features tracking for humans and LLM agents. Preserve project ideas, connect them to features, retain decision context and inspect recorded progress across development sessions.

[Documentation](docs/README.md) · [Getting started](docs/GETTING-STARTED.md) · [Architecture](docs/ARCHITECTURE.md) · [Engineering assurance](docs/ENGINEERING-ASSURANCE.md)

**Product checkpoint:** v0.0.2.15 | **Documentation:** README v0.0.4 candidate

## Overview

Provenistem provides two reusable, host-owned libraries for ideas and features. Records remain with the project, rather than depending on a particular assistant, session, service or external platform. Stable identifiers, explicit relationships and recorded lifecycle states make prior work easier to discover and maintain.

The core is usable manually. Optional dependency-free Python utilities provide validation, derived indexes and structured read-only reports. Provenistem does not grant approval, schedule work, authenticate evidence or release software.

## Core capabilities

| Capability | Description |
| --- | --- |
| Catalog management | Record ideas, features, lifecycle and testing states. |
| Context and relationships | Preserve rationale in optional dossiers and navigate declared links. |
| Prioritization | Review explicit assessments and advisory recommendations. |
| Conversation capture | Preflight proposed changes before any authorized edit. |
| Search and discovery | Retrieve records by literal expressions and structured filters. |
| Revision comparison | Inspect recorded changes between two prepared catalogs. |

[Explore capabilities](docs/CAPABILITIES.md) and the [synthetic example](examples/README.md).

## Architecture

Human and agent readers work with canonical idea and feature records. Optional host-owned context and proposal inputs support the workflow; generated indexes and reports remain derived.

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

**[Browse an existing ideas catalog](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md)** — no installation or Python required. Follow a record ID and inspect the [features catalog](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/features/INDEX.md) for its originating relationships. The project catalog is a separate, older dogfood workspace, not the current blank starter.

To validate a trusted, isolated checkout of the accepted product source, use Python 3 from the portable package directory:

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

The accepted product checkpoint is [v0.0.2.15](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04), integrated in [PR #47](https://github.com/vixttha/Provenistem/pull/47). The recorded Ubuntu and Windows post-merge validation jobs succeeded. Platform claims are limited to the tested revisions and paths; no enterprise security or compliance certification is asserted.

[Verification and compatibility details](docs/ENGINEERING-ASSURANCE.md) · [Documentation verification scope](VERIFICATION.md)

## Project lifecycle

[Product source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04) · [README version history](../README.md) · [Ideas and future work](https://github.com/vixttha/Provenistem/blob/8021c1f917afb2583bf7ac006520a31f76256f24/catalog/ideas/INDEX.md) · [Issue reporting](https://github.com/vixttha/Provenistem/issues)

This is an independent documentation candidate, not the published repository homepage or a new product release. Future ideas are not implemented capabilities. For issue reports, include the selected revision, operating system, command and redacted diagnostics; do not share sensitive records.

## Licensing

See the [MIT license](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/LICENSE), [PolyForm Strict text](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/PROVENISTEM-LICENSE.md) and [scope and installation notice](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/PROVENISTEM-NOTICE.md). Historical MIT grants remain intact. The prospective restriction is bounded to the scheduled optional module in an owner-authorized distribution, to the extent of rights held. See the notice for exact supplemental installation permissions.
