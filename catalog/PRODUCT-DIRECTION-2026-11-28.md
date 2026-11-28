# Owner product-direction notes — 2026-11-28

This is a project-local planning note, not a new portable schema, governance rule, or implementation authorization.

## Existing proposals

- A/B/C: human installation, agent installation and manifest should be shared BNAI methodology. [BNAI #10](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/10). Retain existing Provenistem feature records and do not claim them completed or remove them.
- D: offline project map favored; optimize human visual comprehension and LLM-readable explicit relationships from the same canonical source. Existing IDEA-000005 / FEAT-000011.
- E: optional derived-output receipts favored for later. FEAT-000012.
- F: shared adopter conformance methodology. [BNAI #11](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/issues/11). Methodology does not guarantee automatic execution.
- G: Graphify evidence integration favored only if entirely optional; design remains open. FEAT-000015.
- H: simple dashboard not favored; only reconsider if a materially more useful design emerges. Not added as a new idea.

## New proposals

Options I–Q (nine ideas) and the owner's contextual-dossier idea are captured as IDEA-000012 through IDEA-000021. For I/J/L/M/N/O/P/Q the owner specifically requires benefits for both humans and LLMs without adverse effects; K is favored. Treat these as design requirements to evaluate, not proven absence of tradeoffs.

## v0.0.2.10 selected direction

IDEA-000013, reverse relationship navigation (J), selected for complete planning, not implementation. Proposed design: derive direct incoming and outgoing links from canonical related_ideas and idea_ids, no mirrored fields or inferred edges. Offer human-readable Markdown and deterministic JSON from one read-only computation, selected ID or whole catalog; preserve existing check/build/reconcile contracts, legacy and linked index bytes, rollback and historical license verification. Optional explicitly saved catalog-root Markdown is a possible GitHub browsing view; no default writes or migration. Final CLI, link behavior and acceptance plan require owner review. No version issue or feature implementation claim yet.

## Context dossier exploration

IDEA-000021 records the owner's question about keeping detailed context in separate linked files. Explore optional Markdown dossiers with stable IDs, summaries, alternatives, rationale, relationships and open questions. This note is a project-local example of retaining detail, not a commitment to the eventual layout.
