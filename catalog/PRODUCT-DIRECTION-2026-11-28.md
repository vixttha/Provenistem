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

## Superseding architecture direction — owner decision, 2026-11-28

The owner now selects staged BNAI Layers 1, 2 and 3 for Provenistem, in that order. Layer 1 is the existing persistent branch infrastructure; finish and review its foundation before formally adopting Layer 2 (agent operating contract), then Layer 3 (skills and optional host-specific plugin packaging). Layer 4 (dedicated LLM-first CLI) is deferred until those foundations are mature and separately approved; Layer 5 (MCP) follows only after the CLI has been built and accepted. This order is a Provenistem project decision, not a universal BNAI dependency. Reference: [BNAI layer specifications at ab233103](https://github.com/vixttha/BNAI-Branch-native-agent-infrastructure/tree/ab2331035063800570caca3564f2079fa40c0932/docs/layers).

Current v0.0.2.10 remains the scoped Layer 1 relationship-navigation checkpoint (issue #36, PR #37, candidate 4e78851676c247ad33082392030a0f47b69f4be5); it has passed six public CI jobs and completed exact-head CodeRabbit with no actionable findings. The expanded future architecture does not authorize widening or merging this frozen candidate. Optional existing Python commands are mechanical helpers, not a formally adopted Layer 4 interface. No canonical schema, license, runtime, dependency, other layer, or authority change is authorized by this direction. Finish normal review and seek exact owner approval; retention of browsable dogfood relationship views after integration is an explicitly reviewable catalog operation.

Proposed next planning sequence: (1) inventory Layer 1 responsibilities and actual gaps, reuse existing verified evidence, consider durable contextual dossiers, readable pages and relationships as separately approved product increments; coordinate installation/conformance with BNAI #10/#11 without requiring BNAI runtime. (2) design a compact discoverable project-local operating contract, with read-only discovery, owner-authorized edits, target and revision pinning, context recovery, clear distinction between idea decisions and implementation authority; reuse the existing LIBRARY-AGENT-GUIDE.md instead of duplicating instructions. (3) package bounded catalog-reading, capture/reconciliation and navigation skills; host-specific plugin distribution is optional and must not assume universal invocation or write permission. (4) later define a stable mechanical CLI over the shared validated core; (5) only after its accepted implementation, design scoped MCP interfaces. No subsequent version number or detailed implementation scope is assigned here. No advanced qualification without explicit owner selection.

Keep Provenistem an independent Ideas & Features tracker; VIB continues owning development checkpoints and approvals. Preserve all six laws and prior accepted rights. Existing idea records and earlier planning notes remain intact as history.

## Product-first checkpoint — owner direction, 2026-11-28

Defer the BNAI Layer 1 gap analysis; continue ordinary Provenistem feature development without introducing a dedicated CLI or revising the sequential BNAI adoption direction. v0.0.2.10 is integrated and verified at `465ec8272b08d1231ce04a371adbca57ee8ac08c` (PR #37, closed issue #36). The owner selects v0.0.2.11, IDEA-000021, Dedicated Contextual Dossiers, for planning only. [Proposed design and acceptance](PLAN-v0.0.2.11.md). No product code, development issue, or version candidate is authorized yet. IDEA-000022 records the new Intelligent Idea Prioritization concept; the owner-selected hybrid approach combines contextual understanding and mechanical consistency. Detailed scoring and implementation remain future decisions, no version assigned. Preserve all existing records, rights and VIB authority.

### Decision reconciliation — 2026-11-29

At the owner's explicit request, restore the hybrid prioritization architecture decision for IDEA-000022. The original [record at 32de3e3](https://github.com/vixttha/Provenistem/blob/32de3e356214c48b942aec1518e35a9440c1c09c/catalog/ideas/records/IDEA-000022.json) recorded the selection; [revision 01e7529](https://github.com/vixttha/Provenistem/commit/01e752970d79e27fda66323dfe48fb5de42c6f4c) contradicted it, as documented in the [v0.0.2.11 closure receipt](https://github.com/vixttha/Provenistem/issues/38#issuecomment-7249874162). This correction preserves both historical revisions. The owner selected contextual LLM assessment combined with human review and deterministic mechanical ranking, not a scoring formula, weights, dependency schema, implementation scope, version assignment, or authority to implement, merge or release. Existing checkpoint planning statements remain historical; v0.0.2.11 stays complete.
