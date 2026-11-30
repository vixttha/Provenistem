# Architecture

Documentation for product v0.0.2.15 at [exact source](https://github.com/vixttha/Provenistem/tree/a7b46c2889551ce8558526ecbed7e13d43c97f04). This guide is an orientation layer; the linked product contracts remain authoritative. [Return to product overview](../README.md).

## Canonical responsibilities

The two libraries are canonical for recorded facts. Each idea has a host-local IDEA ID; each feature has a FEAT ID and may declare originating ideas. Related ideas are explicit edges, never inferred prerequisites. Optional context dossiers are host-owned and subordinate to record identity. Assessments and capture proposals are separate host-owned inputs, not new canonical registries.

```text
Human / agent review
  -> explicit authorized record edits
     -> ideas and features (canonical)
        -> generated indexes (derived)
        -> read-only reports (derived)
Optional dossiers / assessments / proposals
  -> selected optional report inputs
```

Authority precedes changes, not the inverse. Reports, evidence references, scores and declared statuses do not authorize work. Indexes are replaceable derived views; records survive sessions in the host repository.

## Knowledge lifecycle

Discuss, capture a reviewable proposal, reconcile against existing IDs, obtain owner permission, edit canonical records, link features, retain context and inspect reports. Record implementation and testing independently of release membership. Never treat proposed capture operations as applied.

## Boundaries

Standalone manual operation; optional helpers; no mandatory model, service, agent harness or peer tool. No second governance system, task scheduler, generalized knowledge manager, automatic synchronization or evidence attestation. No implemented governance adapter; any future host-owned adapter requires its own decision. Read the [scope lock](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/PRODUCT-SCOPE-LOCK.md), [portability contract](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/PORTABILITY-AND-MODULE-CONTRACT.md), [isolation](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/ISOLATION.md) and [one-way boundary](https://github.com/vixttha/Provenistem/blob/a7b46c2889551ce8558526ecbed7e13d43c97f04/packages/provenistem/docs/ONE-WAY-BOUNDARY.md).
