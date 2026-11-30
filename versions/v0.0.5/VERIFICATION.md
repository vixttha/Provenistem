# Verification scope — v0.0.5

Product checkpoint: v0.0.2.16 at `7f16b16415fcc3620106c18eaac1b3e47211569b`; project catalog: `6a15bbfc2f96511bb0aec802179dd7e589b45578`. The exact product checkpoint and historical CI evidence remain separate from README-candidate verification. Prior v0.0.4 evidence remains at [the historical receipt](../../evidence/v0.0.4/README.md).

## AC-24 — Desktop and narrow rendering (conditional)

**Disposition: conditional. No owner waiver or unconditional pass is asserted.**

The recorded local rendering review used hash-matched local Mistune/Chromium previews of the README HQ candidate and the separate public-layout homepage. The reviewed homepage blobs were:

- README HQ candidate: `08fb37aa1c7de3759b93cad96df9112a0fe8edeb`
- Public-layout homepage: `246ff218df5a955d714cdfd9735b883a9e6c510f`

The review covered eight viewport/theme combinations: both homepage previews at 1280px and 375px, in light and dark themes. The page widths matched their viewports, both tables fit, and four primary links were reachable in the intended Tab order. Visual inspection was limited to the public-layout homepage opening at desktop/dark and mobile/light.

Known narrow-layout behavior was recorded rather than hidden: capability headings and priority labels can wrap across lines, and a command example requires horizontal scrolling within its content area. These observations are not a claim that every supporting page has been rendered or that the live GitHub Markdown renderer behaves identically.

**Not verified:** live GitHub rendering of the homepage and rendered review of all supporting documentation pages. The local CSS preview is not GitHub's production renderer. AC-24 therefore remains conditional until those checks are completed or the owner separately disposes of the remaining limitation.

## Ordinary candidate verification

The exact final README candidate is checked by [the README candidate workflow](../../.github/workflows/readme-candidate.yml). It runs the static documentation checks, synthetic catalog walkthrough and clean consumer adoption replay on Ubuntu and Windows. The exact candidate commit and successful per-platform run are recorded in the revision-bound [v0.0.5 evidence receipt](../../evidence/v0.0.5/README.md).

Product v0.0.2.16 post-merge CI is historical product evidence, not a new product regression run for this documentation-only candidate. No product code, canonical product catalog, package licensing, VIB state or product-main content is changed by this work.

## Public-layout preview boundary

The public-layout preview is rebuilt as a separate commit based on the accepted product checkpoint. It is not promoted to a branch, merged into `main`, or published as the repository homepage. Static link verification is recorded separately from rendered-page verification. The preview itself is not represented as having run product CI.

No advanced qualification, product engineering, release, homepage publication or owner acceptance is implied by this verification record.
