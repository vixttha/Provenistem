# README v0.0.2 — bounded validation record

Status: candidate, not accepted or published. Product source a7b46c2889551ce8558526ecbed7e13d43c97f04; README baseline 6c6d05683eb5caec0bb7d18bb808b265840315c8; technique library 88feb6971d2f49c530535f09d0defb1e9e1808bf. Prior product CI is evidence of product qualification only.

## Work packages

- WP-01: Freeze v0.0.1 — candidate material prepared
- WP-02: Record 48-technique hybrid — candidate material prepared
- WP-03: Establish visual identity requirements — candidate material prepared
- WP-04: Build section architecture — candidate material prepared
- WP-05: Prepare synthetic demonstration catalog — candidate material prepared
- WP-06: Write introduction and capabilities — candidate material prepared
- WP-07: Develop architecture and lifecycle visuals — candidate material prepared
- WP-08: Develop human and agent Quickstarts — candidate material prepared
- WP-09: Document intelligence capabilities — candidate material prepared
- WP-10: Bind technical claims — candidate material prepared
- WP-11: Preserve licensing and scope — candidate material prepared
- WP-12: Navigation and accessibility checks — static link checks and accessibility review pending exact readback
- WP-13: Desktop and narrow-width rendering — rendered review pending
- WP-14: Verify examples and commands — ordinary walkthrough pending observed CI result
- WP-15: Internal Auditor review — final adjudication pending
- WP-16: Freeze candidate for owner acceptance — final adjudication pending

## Acceptance criteria

- AC-01: 48 techniques accounted for — candidate review required
- AC-02: Claims match pinned revision — candidate review required
- AC-03: Independent README version — candidate review required
- AC-04: Human and agent routes — candidate review required
- AC-05: Synthetic demonstration preserves authority — candidate review required
- AC-06: Commands and expected results verified — requires observed validation/readback
- AC-07: Diagrams have text equivalents — candidate review required
- AC-08: Links and anchors resolve — requires observed validation/readback
- AC-09: Desktop and narrow-width readability — requires observed validation/readback
- AC-10: No personal or confidential data — candidate review required
- AC-11: Historical MIT and bounded licensing preserved — candidate review required
- AC-12: Planned vs implemented distinct — candidate review required
- AC-13: v0.0.1 intact — requires observed validation/readback
- AC-14: Main, VIB and catalog unchanged — requires observed validation/readback
- AC-15: Candidate separate from homepage — candidate review required

Ordinary CI is isolated to readme-hq and uses GitHub-hosted Ubuntu and Windows. No product regression rerun, advanced qualification, independent-agent attestation or homepage publication. The actual CI run, rendered review and final Head verdict must be reported from observed evidence, not inferred from the existence of a workflow. A static SVG/text review is not an actual GitHub desktop or narrow-width render.

## First replay and bounded correction

[First ordinary run](https://github.com/vixttha/Provenistem/actions/runs/46352098313) failed on both platforms in the documentation checker: the query digest object was passed to subprocess instead of its digest string; Windows also decoded non-UTF-8 output. Corrected the checker to invoke the pinned helper in UTF-8 mode with bytecode writes disabled, extract the exact query digest, and strengthen pending-capture, search identity and comparison assertions. No product files changed. A new run is required; the first result remains failure.
