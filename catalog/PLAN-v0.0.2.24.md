# PROV-HAR-024 Revision 1 — Human & Agent Adoption Readiness
Status: FINAL PROPOSED SPECIFICATION — OWNER FREEZE PENDING. All 40 design answers accepted; this document does not authorize implementation, merge, publication or distribution.
Goal: make existing Provenistem usable by a fresh human or fresh agent, without expanding Ideas & Features scope. Architecture: documentation and development-only rehearsal; existing portable package, three helpers, two canonical record types and optional integrations remain unchanged. Technology: existing GitHub web interface, Git, Markdown, JSON, Python 3.12 standard library for ordinary CI only; no new dependencies. Single-agent Head → Worker → Validate → Internal Auditor → Head; no parallel agents. No user-local installs.

## 1. Exact basis and prerequisite
- Product main and v0.0.2.23 snapshot: 1b19e2b6f64cd93134a82fb0d599c450e9e62abf; tree 91fb386701a1e2ca6083f2295cc34eba53af3003; portable tree 21df82115fd34f2564c7f1fa2d2fe74dad1a09cf. .23 distribution manifest SHA-256 9c431054fee11a63dd57c0b98339604fcd30609cfea156e0696dc0ba2fee985d. Production qualification runs 46916058679 and 46916058842; issue #66 closed.
- Catalog: Provenistem 61498fd9bfddff586ac2eadf612f803c2a84c6a9 (tree f2e63dd59f00632e40b71773df6b874b16446525), 22 ideas, 26 features. FEAT-000008 and FEAT-000009 planned, empty evidence, release membership NOT_ASSERTED. Preserve their exact acceptance wording and IDEA-000001/2/3/4 links; supporting FEAT-000005/006/010 and all other records unchanged.
- Veraphify fb4ac3b45dd48f661ddb41c004b821c84762d94f (tree ed707706b0bf9ec2994f4a6a2e2ef7c05494f699). All 25 checkpoints (24 product snapshots + .5 workspace-only), 40 reconciled evidence identities (39 product, 1 workspace exclusion), 0 unmapped; 24 retained, 13 changed evidence, 2 original production-only; 185 resolved test-definition references, 154 graph selections, 36 implementation lookups. Strict review 46930871024; actual canonical 46931968043, 46931967925, 46931967953, all 9 jobs passed. Preserve failed collection runs 46927150457 and 46927775133, successful 46929006971. Evidence identities are not canonical features; graph anchors are not proof of test execution or semantic correctness.
- VIB 962aa2260c97adebfe9d8a5921390ff89779c29a unchanged; native allocation deferred; no VIB workflow claim. Freeze scope: PROVENISTEM-SCOPE-2026-11-12 and ENGINEERING-ECOSYSTEM-LAWS-001. Main, historical snapshots, tags/releases, other workspaces protected.

## 2. Accepted decision ledger (Q01–Q40)
| Question | Accepted answer |
| --- | --- |
| Q01 | Human and agent adoption readiness. |
| Q02 | No new product capabilities; improve existing workflows. |
| Q03 | Standalone; integrations optional. |
| Q04 | Simple defaults, existing optional advanced capabilities. |
| Q05 | Beginner-friendly human guidance. |
| Q06 | GitHub browser-only route; no terminal requirement. |
| Q07 | Synthetic examples and existing templates. |
| Q08 | Beginner and advanced routes within existing documents. |
| Q09 | Provider-independent instructions. |
| Q10 | Branch discovery, exact revision, verified entrypoint. |
| Q11 | Read-only capability discovery through existing documentation. |
| Q12 | No reliance on earlier conversation history. |
| Q13 | Only owner-authorized writes. |
| Q14 | Dedicated project-owned branch-first workspace. |
| Q15 | Basic 25, Tools 28, Full 35 files. |
| Q16 | Exact commit, manifest and verified file identities. |
| Q17 | No new installer or runtime. |
| Q18 | Missing, stale or ambiguous target stops before writing with actionable diagnostics. |
| Q19 | Preserve existing records; no silent replacement or migration. |
| Q20 | Classify, report and preserve local differences. |
| Q21 | Retain previous qualified compatibility. |
| Q22 | Preserve recoverable partial work; no automatic deletion. |
| Q23 | Correct actual branch-relative discovery entrypoint. |
| Q24 | No project-map redesign. |
| Q25 | Organize existing capabilities by user task. |
| Q26 | No schema or canonical identity changes. |
| Q27 | Synthetic examples only. |
| Q28 | Licensing and historical rights unchanged. |
| Q29 | Preserve all ten limits. |
| Q30 | Preserve 321 package and 14 lifecycle methods. |
| Q31 | Disposable fixtures and separate genuine workflow witnesses. |
| Q32 | Explicit negative cases for missing, stale and ambiguous targets with zero unauthorized writes. |
| Q33 | Ordinary free public Ubuntu and Windows runners. |
| Q34 | Real fresh human browser rehearsal; never substitute automation. |
| Q35 | Target adoption documentation only; defer comprehensive README HQ revamp. |
| Q36 | Regenerate manifest only for authorized changed payloads. |
| Q37 | Map .24 only after separately authorized integration. |
| Q38 | Agent independently makes routine decisions within frozen specification. |
| Q39 | Stop on material scope conflict, unresolved failure, invariant breach or final acceptance. |
| Q40 | Separate exact-candidate owner merge and release authorization. |

## 3. Architecture decisions (12)
| ID | Decision | Accepted questions | Contract |
| --- | --- | --- | --- |
| D01 | Scope and simplicity | Q01, Q02, Q03, Q04, Q24, Q25 | Keep Ideas & Features product; improve task-oriented navigation, no new feature, dependency or map behavior. |
| D02 | Human route | Q05, Q06, Q07, Q08, Q34 | Beginner browser-only path, existing examples and templates, optional advanced instructions; real human witness required. |
| D03 | Agent route | Q09, Q10, Q11, Q12, Q13 | Provider-neutral fresh-session discovery, read-only preflight, explicit authority. |
| D04 | Branch and exact source | Q14, Q15, Q16, Q17, Q18 | Dedicated target, three unchanged profiles, exact source and guarded publication; no installer. |
| D05 | Preservation | Q19, Q20, Q21, Q22 | No clobber; reconcile local differences; preserve old compatibility and interrupted work. |
| D06 | Discovery contexts | Q23 | Differentiate branch-relative catalog marker from package-root marker; verify actual path at pinned ref. |
| D07 | Immutable product contracts | Q26, Q27, Q28, Q29 | Unchanged schemas, identities, legal bytes, all ten limits; synthetic data. |
| D08 | Evidence | Q30, Q31, Q32, Q33 | Keep all inherited tests; ordinary runner fixtures and genuine witnesses; negative target checks. |
| D09 | Documentation and manifest | Q35, Q36 | Narrow adoption documents; rebuild only three changed payload rows; no README HQ overhaul. |
| D10 | Version evidence | Q37 | Map .24 after authorized integration only. |
| D11 | Autonomy | Q38, Q39 | One agent, sequential Head–Worker–Validate–Internal Auditor–Head; routine in-scope choices, stop on material conflict. |
| D12 | Owner gates | Q40 | Exact candidate acceptance precedes merge; release, real adopter upgrade and advanced qualification separately authorized. |

## 4. Global preservation contract
Preserve 321 package regression methods, 14 lifecycle methods and ten populated adopter source/copied obligations; ordinary Ubuntu/Windows baseline had 1324 passes, 8 expected Ubuntu platform skips, zero failures. No new skips or weakened checks. Preserve ten resource limits: manifest 64 KiB; payload 8 MiB each; payload aggregate 32 MiB; schema 64 KiB; record 64 KiB; combined core 128 MiB; 10,000 entries/section; JSON depth 96; comparison chunk 64 KiB; index 16 MiB. Preserve Q07/Q08 and all historical evidence. Residual limitations remain: manual retained-original recovery after interruption, hard-linked managed index refusal, oversized >16 MiB index refusal. No automatic recovery or limit change. Preserve eight legal policy-pinned blobs and two historical archive trees, all licenses/notices and prior rights; no repinning. All six engineering laws remain unchanged. No new installer, schema, CLI, API, service, scheduler, mandatory provider, map redesign or dependency.

## 5. Technical contracts (16)
| ID | Contract | Exact behavior |
| --- | --- | --- |
| T01 | Source identity | Bind full 40-hex source commit, repository identity, exact package path and independently approved manifest SHA-256. Candidate manifest digest is recorded externally after generation; no self-referential commit/digest. Read Git blobs at pinned commit; recheck before writing. No mutable branch/tag alone is a source pin. |
| T02 | Target identity | Require explicit repository identity, full refs/heads/<branch>, expected head SHA or explicit authorized creation from exact base SHA, target library path, profile and permission. Reject missing, stale, ambiguous or protected target; no default branch fallback. Dedicated branch only, no merge to main. |
| T03 | Profile inventory | Basic = 24 manifest payloads + manifest (25); Tools = Basic + 3 tools (28); Full = Tools + 7 tests (35). Select exactly entries by existing groups, preserve empty .gitkeep, byte identity and relative paths; exclude real records and development artifacts. |
| T04 | Read-only preview | Use existing adopter planner when available, otherwise manual equivalent with same path review. Enumerate all selected paths with source bytes/size/digest, destination condition and proposed action. Existing planner actions remain ADD, SAME, KEEP_HOST, REVIEW_LOCAL_DIFFERENCE, CONFLICT_DIRECTORY; no new runtime action enum. Reject collisions/unsupported types before mutation; preview is not permission. |
| T05 | Authorized copy and lease | Agent uses existing host tooling with guarded ref update against expected head, only approved paths and exact tree delta; if guarded write cannot be established, stop and report. No force, delete, unapproved branch creation, cross-branch writes or partial silent overwrite. Browser route uses explicit branch and per-commit review; it cannot promise atomic multi-file/CAS operations. |
| T06 | Human browser route | Start from approved exact source, read neutral README/adoption guidance, create authorized dedicated branch from exact base, select Basic by default, copy only reviewed nonconflicting paths, add synthetic idea and linked feature via templates, update or explicitly mark indexes stale, open both records and verify links. Browser editing may normalize bytes; if exact identity cannot be verified, report unqualified partial/manual use, not a manifest-qualified installation. |
| T07 | Fresh agent route | From a fresh session with repository access and no earlier conversation, resolve branch/ref and entrypoint, recover scope and authority, preview exact paths and source/target identities, get explicit fixture write authority, perform guarded copy, read back ref/tree and records, report exact evidence. No provider/model-specific prompt or mandatory plug-in. |
| T08 | Contextual discovery | Root-installed portable README and guide retain identical schema_version 1 marker with entrypoint LIBRARY-AGENT-GUIDE.md relative to package root. Development main README's marker targets Provenistem branch with entrypoint packages/provenistem/LIBRARY-AGENT-GUIDE.md. Proposed catalog root README marker uses same branch-relative nested path; verify actual pinned blob. Identical declarations are compatible; contradictory/unsafe/absent entrypoints report UNVERIFIED, do not scan/fallback-write. Catalog actual marker correction staged separately; no installed-package upgrade. |
| T09 | First-use and existing tools | Use existing schemas/templates and canonical records. Preserve IDs, links, evidence and status semantics. Browse, validate, build, search, traceability, record pages, category navigation and offline project map explained by task using existing documented commands; no new command, schema or map design. |
| T10 | Preserve and recover | No modification of preexisting destination files, local docs/schemas, records/indexes, notices, unrelated refs, context or historical snapshots without separate authority. Existing destination plan is advisory. Repeat preview before retry; retain partial work and list committed/uncommitted paths; no automatic cleanup or migration. Keep accepted .23 residual limitations explicit. |
| T11 | Manifest and legality | Only three portable payload docs may change; regenerate their size/hash rows with existing independent verifier, all other rows/bytes/groups/modes unchanged. Preserve all legal pins, policy, notices and historical rights, restrictions and approval boundaries; no distribution license changes. |
| T12 | Fixture architecture | One development-only Python stdlib + existing Git rehearsal examples/check_branch_adoption.py, invoked by ordinary CI. Temporary local repositories on runners only, no remote write/network dependency for this fixture; synthetic host, source and exact ref snapshots. Use existing scripts rather than replicating product planner logic. Establish RED negative controls before GREEN; no product runtime change. |
| T13 | Evidence and genuine witnesses | Ordinary fixture receipts contain exact candidate/source/manifest/target before+after refs/tree, planned and actual paths, result/diagnostics, runner/job and preserved hashes; no secrets or personal data. Separate real fresh human browser and fresh agent session demonstrations using explicitly owner-authorized synthetic disposable workspace and candidate copy permission; distinguish actual observations from simulations. Neither fixture nor approval certifies a real adopter. |
| T14 | Qualification and scope | Existing validate.yml adds one unconditional ordinary fixture step without weakening any existing step or trigger; audit lifecycle explanation appended. Existing 321 package,14 lifecycle,10 populated adopter obligations, all resource limits and six engineering laws preserved. Public GitHub Ubuntu/Windows ordinary runners, normal CodeRabbit, same-agent IA and Head, no advanced qualification. |
| T15 | Documentation boundary | Narrow current/historical checkpoint labeling, quick start, adoption, agent discovery, examples and evidence guidance. Keep existing doc history; no full README HQ refresh, feature catalog additions or policy rewrites. |
| T16 | Lifecycle authority | Only approved specification enables implementation; exact candidate + all evidence returned for owner review. No integration, release, tag, adopter upgrade, VIB allocation or .25. Separate integration gates cover actual main CI, exact snapshot, evidence-only canonical catalog update and .24 Veraphify map. |

## 6. Engineering path envelope
Proposed isolated development branch `development/v0.0.2.24` from exact .23 main, only after owner freeze. Twelve authorized candidate paths (eleven existing, one new); narrower actual delta acceptable if all criteria met.
1. `README.md`
2. `packages/provenistem/README.md`
3. `packages/provenistem/LIBRARY-AGENT-GUIDE.md`
4. `packages/provenistem/docs/ADOPTION.md`
5. `packages/provenistem/DISTRIBUTION-MANIFEST.json`
6. `docs/GETTING-STARTED.md`
7. `docs/ADOPTION.md`
8. `docs/AGENT-INTEGRATION.md`
9. `examples/README.md`
10. `examples/check_branch_adoption.py` (new, development-only)
11. `.github/workflows/validate.yml`
12. `audit/CI-LIFECYCLE.md`

Three portable payload docs change: package README, package agent guide, package adoption guide. Manifest changes only those three existing rows (size/hash); no inventory or group additions. Independent verifier remains unchanged. Existing test modules and all three helpers remain byte-identical. Workflow change is limited to one unconditional fixture step, working-directory repository root, `run: python -B examples/check_branch_adoption.py --source packages/provenistem` after existing legacy upgrade step and before clean checkout check. Existing job matrix, triggers, pinned actions, permissions and all existing steps remain unchanged. Explicit freeze acceptance is required for this protected workflow change.
Separate workspace review candidate: `review/provenistem-discovery-024` from exact catalog baseline; only root README.md may change, add one schema-version-1 branch-relative marker pointing to existing packages/provenistem/LIBRARY-AGENT-GUIDE.md. Actual canonical workspace change only under G03. No copy of current product into catalog branch, no schema or record migration. Proposed G03 evidence-only record paths are catalog/features/records/FEAT-000008.json and FEAT-000009.json (evidence and status only where supported; preserve criteria and links), plus derived catalog/features/INDEX.md only if required by existing status/index contract and separately authorized. No other records. These are separate from twelve product paths. Planning branch is documentation only, never merged into main.

## 7. Rehearsal and evidence contract
Development-only unittest script interface: `python -B examples/check_branch_adoption.py --source packages/provenistem`; exit 0 only when every applicable scenario passes, nonzero for any assertion/error, print F01–F12 with explicit outcome and actual test counts; no silent skip or partial success. Run from repo root on both ordinary public runners. Use temporary directories and Git repos, no remote mutations, no product import except existing documented helper subprocesses, no installer shipped. Each fixture snapshots all refs and tracked blob IDs/modes, independent expected inventory, and relevant filesystem bytes. Synthetic author identity only; no personal data. Negative controls must demonstrate the guard actually rejects the invalid operation, not just print a message. Before implementing each group record failing witness where applicable, then verify corrected test; retain failed evidence. Platform-dependent existing link/junction checks continue in inherited suite; do not add new required admin privileges.
| ID | Method | Required assertions |
| --- | --- | --- |
| F01 | test_exact_profiles | Independently select 25/28/35 paths from manifest; all size/digest/mode and Git blob identities match, exact tree delta; no extras. |
| F02 | test_first_records_and_preview | Synthetic target branch, exact preview, authorized guarded update; one IDEA and linked FEAT, schema-valid, readable, index accounted for; all other refs unchanged. |
| F03 | test_preserve_existing_host | Preseed host docs, schema, records, index and notice; compare every original blob and unrelated ref after preview/refusal; no clobber. |
| F04 | test_missing_target | Missing ref without explicit creation approval rejected with named ref and next action; all refs/tree unchanged. |
| F05 | test_stale_target | Advance ref after preview; compare-and-swap with old SHA fails, preserve concurrent commit and all other refs. |
| F06 | test_ambiguous_target | Ambiguous shorthand or multiple matching refs rejected; full ref required; no fallback. |
| F07 | test_wrong_source_pin | Wrong/unavailable commit or manifest digest and altered selected payload rejected before copy/ref write. |
| F08 | test_authority_and_guard | Missing explicit permission, protected target or unsupported guarded writer rejected without mutation. |
| F09 | test_destination_collision | Existing conflicting file/directory/catalog marker and local differences classified; report no write. |
| F10 | test_unsafe_paths | Case-collision, lexical escape, unsupported/link path and path type mismatch rejected or explicitly platform-gated according to inherited guarantees; no unsafe write. |
| F11 | test_interrupted_rehearsal | Simulated interruption after reviewed partial step; retain work, re-preview exact state, no auto-deletion or blind retry. |
| F12 | test_discovery_and_integrity_claims | Root/nested marker, identical duplicate vs conflicting, missing/unsafe entrypoint; browser-normalized bytes cannot be certified; report unverified, no write. |

Real witness gate: actual fresh human GitHub website-only rehearsal (AC01/02/13/14) and actual fresh agent session (AC03/04/16) require an explicitly approved disposable synthetic workspace, exact candidate copying permission, participant/session without prior walkthrough context, actual observed actions and pre/post readback. A CI fixture or agent simulation cannot stand in for a human. Browser copy may fail exact-byte verification; mark incomplete rather than claim qualified installation. No real adopter or paid/advanced qualification. If genuine witness unavailable, stop at acceptance gate and return missing evidence; do not mark inherited criteria satisfied. No personal identity or credentials in public receipts.

## 8. Work packages (14)
| ID | Responsibility | Files/boundary | Deliverable and check | Acceptance |
| --- | --- | --- | --- | --- |
| WP01 | Historical intelligence | None (already completed) | Verify exact canonical Veraphify fb4ac3... and nine canonical jobs; retain 25 maps and 40 identities. | AC23 |
| WP02 | Baseline and authority | None before freeze | Reconfirm baseline, plan blob, all refs, approved scope and witness permission boundary; only after freeze create isolated development/v0.0.2.24 from exact main. | AC17,AC25 |
| WP03 | Human adoption | packages/provenistem/README.md; packages/provenistem/docs/ADOPTION.md; docs/GETTING-STARTED.md; docs/ADOPTION.md | Write browser-only Basic route with exact source, branch creation, reviewed per-path copy, no-clobber, synthetic first records; verify docs against F01/F02/F03/F12 and real witness. | AC01,AC02,AC06,AC12,AC13,AC14 |
| WP04 | Agent adoption | packages/provenistem/LIBRARY-AGENT-GUIDE.md; docs/AGENT-INTEGRATION.md | Document fresh-session discovery, explicit authority, exact preview, guarded writes and readback; test F02/F04–F08 and real witness. | AC03,AC04,AC07,AC08,AC16,AC17 |
| WP05 | Discovery correction | README.md; packages/provenistem/README.md; packages/provenistem/LIBRARY-AGENT-GUIDE.md; docs/AGENT-INTEGRATION.md; separate workspace README candidate | Preserve portable root markers; correct development branch target path and stage isolated catalog root marker candidate from exact catalog baseline; verify marker/path consistency and F12; no canonical update yet. | AC15,AC16 |
| WP06 | Source and target verification | packages/provenistem/docs/ADOPTION.md; packages/provenistem/LIBRARY-AGENT-GUIDE.md; docs/ADOPTION.md | Specify exact source and external digest, target/ref/base/root/profile and dispositions; verify F04–F08. | AC04,AC05,AC07,AC08 |
| WP07 | First-use guidance | packages/provenistem/README.md; docs/GETTING-STARTED.md; examples/README.md | Document existing templates, canonical link, index state and existing commands by task; verify F02. | AC12,AC13,AC24 |
| WP08 | Preservation and interruption | packages/provenistem/docs/ADOPTION.md; docs/ADOPTION.md; packages/provenistem/LIBRARY-AGENT-GUIDE.md | Explain collision classifications, historical compat, recoverable partial work and existing limitations; verify F03/F09–F11. | AC02,AC09,AC10,AC11,AC14 |
| WP09 | Synthetic fixture positive paths | examples/check_branch_adoption.py; examples/README.md | Create development-only stdlib unittest rehearsal, F01–F03, exact Git tree/ref comparison, no remote writes. Run RED with deliberately wrong expectations, then GREEN with correct fixture mechanics. | AC06,AC07,AC09,AC12,AC21 |
| WP10 | Synthetic fixture negative paths | examples/check_branch_adoption.py | Add F04–F12, deliberate wrong-source/ref/unsafe controls with zero prohibited writes; establish each negative witness and run suite. | AC04,AC05,AC08,AC10,AC11,AC14,AC15,AC17,AC21 |
| WP11 | Docs and distribution | README.md; packages/provenistem/DISTRIBUTION-MANIFEST.json; audit/CI-LIFECYCLE.md; .github/workflows/validate.yml | Finalize only narrow docs; regenerate manifest with existing --emit and verify exact three changed rows; add unconditional fixture step; append lifecycle note, preserve old policy and workflows. | AC18,AC19,AC23,AC24,AC25,AC26 |
| WP12 | Qualification and genuine witnesses | No additional product paths | Run ordinary exact-head Ubuntu/Windows CI, engineering laws, existing qualification, F01–F12; collect separate actual human/agent witness receipts on authorized disposable workspace. If witness unavailable, mark blocked, do not downgrade criterion. | AC01–AC26 |
| WP13 | CodeRabbit and Internal Auditor | Authorized paths only for bounded defects | Normal CodeRabbit review, reconcile findings, independently compare against baseline and accepted decisions in same-agent IA phase; requalify any corrected head. | AC18–AC27 |
| WP14 | Head return | None | Triple-check exact head, tree, receipts, manifest, scopes and AC matrix; return one final candidate for separate owner acceptance. | AC28 |
WP01 completed at design time; WP02–WP14 are not authorized until owner freeze. Sequential execution, routine bounded corrections allowed within frozen contract; after any correction rerun affected and final exact-head qualification. Unresolved failure, scope/authority conflict, changed baseline or invariant violation stops.

## 9. Acceptance criteria (28)
AC01–AC04 reproduce the four canonical inherited criteria verbatim. AC05–AC28 are added engineering/verification obligations, not new canonical features.
| ID | Basis | Acceptance requirement | Required evidence |
| --- | --- | --- | --- |
| AC01 | FEAT-000008 inherited | A fresh user creates the dedicated branch, adds one idea and one linked feature, and can open both records. | Real fresh human browser witness; exact branch, records and readback. |
| AC02 | FEAT-000008 inherited | A rehearsal proves no existing host files or records are overwritten. | Human rehearsal and pre/post Git blob/tree inventory; unrelated refs unchanged. |
| AC03 | FEAT-000009 inherited | A fresh agent previews the exact paths and changes only the selected branch. | Fresh agent session witness with preview, permission, guarded write and exact ref/tree readback. |
| AC04 | FEAT-000009 inherited | A missing, stale, or ambiguous target halts the write and returns an actionable diagnostic. | Fixture F04–F06 and actual agent negative-path demonstration; no writes. |
| AC05 | Source binding | Full source repository/commit, package path and external manifest SHA-256 established; mismatch stops before mutation. | F07; wrong SHA/digest and unavailable source. |
| AC06 | Exact profiles | 25/28/35 paths, groups, empty placeholders, raw bytes and relative paths match independent manifest selection. | F01; verify every file; no extras. |
| AC07 | Target preview | Explicit repository, branch, expected head/base, root, profile, permission and all path dispositions present before write. | F02; exact preview compared to expected tree. |
| AC08 | Guarded update | Concurrent ref change, missing guard or unauthorized/protected target produces no target write; no fallback or force. | F05,F08; stale CAS negative and protected target. |
| AC09 | No clobber | Existing files, records, schemas, indexes, notices and local docs preserved; no unapproved ref changes. | F03,F09; exact pre/post blobs and all refs. |
| AC10 | Collision handling | Directory/file, existing catalog, case/path ambiguity, linked or unsupported paths are reported and blocked when unsafe. | F09,F10; inherited .23 hardening remains intact. |
| AC11 | Repeat/recovery | Repeat preview and interrupted attempt preserve prior work and report precise state; no automatic deletion or blind retry. | F11; before/after inventory. |
| AC12 | First records | Synthetic idea and feature conform to existing schemas, link by ID and are openable; index accuracy or explicit stale notice. | F02 and genuine witnesses; existing check/build on Tools/Full. |
| AC13 | Human independence | Browser-only documented Basic path has no required terminal, Python, agent, paid service or local install. | Real browser witness; optional advanced route separate. |
| AC14 | Browser integrity honesty | Document per-commit review and limitations; no claim of atomicity or full manifest qualification without exact bytes. | F12 and human witness; missing evidence remains unverified. |
| AC15 | Discovery | Correct branch-relative marker on candidate catalog README and main orientation; portable root markers unchanged; exact existing entrypoint verified. | F12; rooted/nested/missing/conflicting/unsafe cases; canonical actual correction is G03. |
| AC16 | Fresh-session independence | Agent recovers scope, instructions, capability and target from pinned repository without prior chat or provider dependency. | Fresh agent witness and F12. |
| AC17 | Authority | Discovery and preview remain read-only, no implicit write permission or automatic install, merge or release. | F08; guidance review and no unauthorized refs. |
| AC18 | Runtime and schema preservation | All three tools, seven test files, schemas, examples outside envelope, map behavior and ten resource limits remain byte-identical. | Exact Git tree comparison and inherited regression. |
| AC19 | Manifest preservation | Only three authorized portable docs and manifest change; unchanged rows identical; independent verifier passes. | Manifest compare; 34 payloads and 35 full paths. |
| AC20 | Inherited regression | All 321 package and 14 lifecycle methods plus 10 populated adopter obligations retained; no failures or new skips. | Actual Ubuntu/Windows job logs; preserve prior documented platform skips. |
| AC21 | Fixture coverage | All F01–F12 scenario groups pass independently on both ordinary runners; negative cases prove zero prohibited writes. | Exact logs and results; no mock-only success. |
| AC22 | Witness integrity | Real human and fresh agent receipts distinct from synthetic CI; no private/personal data; missing witness blocks feature acceptance. | Review genuine observations and exact source/target/delta; no fabricated witness. |
| AC23 | Legal/history preservation | All protected legal blobs, historical archives, six laws and 25 historical checkpoints preserved. | Independent baseline compare; no repinning. |
| AC24 | Narrow docs | Task-based beginner/advanced guidance, historical/current labels, no new product functionality or broad README overhaul. | Review exact docs delta and links; no personal data. |
| AC25 | Path and branch envelope | Main candidate touches exactly authorized subset of 12 paths; separately staged workspace candidate only its one README; no other refs change except authorized development/fixture refs. | Compare candidate and refs against pinned baselines. |
| AC26 | Ordinary qualification | Existing ordinary public Ubuntu and Windows validation and engineering-law checks, new fixture step, no weakened checks; all required exact-head runs pass. | CI raw evidence and candidate SHA; no advanced qualification. |
| AC27 | External and internal review | Normal CodeRabbit issues reconciled, same-agent Internal Auditor verifies invariants, evidence and acceptance matrix. | Exact review revision, resolved findings or explicitly blocked acceptance. |
| AC28 | Head return | Return exact candidate SHA/tree, manifest digest, checks, witness evidence, preservation comparisons, known limitations and AC01–28 matrix; do not merge. | Head review; owner approval is separate. |

## 10. Separate integration gates — not authorized here
G01: owner accepts exact WP14 candidate SHA/tree, digest, all criteria and known limitations, then separately authorizes merge. No automatic merge.
G02: actual main public CI and engineering-law qualification; exact .24 snapshot from verified main; preserve every historical ref. Stop on drift/failure.
G03: separate authorized canonical catalog reconciliation: prove root discovery marker on actual catalog revision, retain old installed package and all records; only evidence/status of FEAT-000008/009 and derived feature index if necessary and explicitly authorized. Verify structural catalog and actual readback; no unsupported testing/release membership claims.
G04: separately authorized .24 Veraphify map on exact new production and version snapshot; ordinary strict replay and scope preservation. No release, tag, VIB allocation, adopter upgrade, README HQ revamp or .25 without separate authority.

## 11. Review focus and stop conditions
- Browser-only editing may alter file bytes; AC14/F12 prevents false certification, and genuine human witness remains mandatory.
- Missing or ambiguous target and concurrent head change; F04–F06 require zero unauthorized ref mutations.
- Discovery root versus nested layout and contradictory marker; F12 verifies fail-closed distinction.
- Existing host collisions or interruption; F03/F09–F11 preserve original bytes and partial work.
- Source mismatch or missing approval/guard; F07–F08 stop before writes.
Planning does not change product or canonical workspace, and is not freeze approval. No remaining design question requires individual owner input. Owner should review and accept this exact revision once; execution remains in the established single-agent workflow.
