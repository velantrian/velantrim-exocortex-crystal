# 🧾 Crystal AI Work Log

This compact log records material decisions, exact evidence, limitations and hand-offs. It does not replace Git history, issues, pull requests, `CHANGELOG.md` or Notion.

## 2026-12-25 — `reconcile.supersede()` writes the replacement's read verdict · merged (#522)

- Base: `main@2dd202ee7ae4088734b02db8fcb833905cda2e7b`. PR #522 merged as `d083954bc592a561213364e1bb67ea664e80433c` (head `e11a5e5a33294f93d4f32f2a77599f5b69bb6a21`); the PR's hosted checks, including Python 3.11 and 3.12 with the coverage gate, passed. The hosted checks on the merge commit passed 9/9.
- Defect (reproduced, mock and SQLite L3): the replacement reached physical L3 without `truth_status`, so strict reads refused it while the old fact was already Deprecated. `review.supersede()` was not affected.
- Change: when the call runs Guardian and TruthGate itself, the verdict comes from `_truth_status_for()` on the promoted record. The gates and the promotion CAS now use one snapshot. `enforce_gate=False` writes no verdict.
- Local Python 3.13 without the optional HTTP dependencies: 2657 passed, 21 skipped, 9 failed; the same 9 fail on the base (`fastapi` not installed). Coverage gate not run locally; hosted CI ran it.
- Documentation impact: `GITHUB_ONLY`. Admission owner and authority rules unchanged.

## 2026-11-29 — Post-#519 documentation reconciliation (historical checkpoint)

- Source: `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 merged; Issue #504 closed. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) is 9/9 SUCCESS; it is existing GitHub evidence, not a run in this reconciliation.
- Current #519 boundaries are restated in English and all nine locale root READMEs plus the 11 existing D1–D5 files per locale: schema v7; content-free one-source confirmed lineage; ordinary conflict `SUPERSEDE` is not causality; cascade recovery is bounded and not admission; producer coverage/multi-source remain unresolved; no global copy deletion, distributed exactly-once or GDPR claim.
- Old localization hashes/status markers and D1–D5 manifests are preserved as historical checkpoints. The review overlay was marked `IN_PROGRESS` at this checkpoint; no native-speaker certification or Arabic RTL rendering is claimed.
- PR #518 remains a conflicting Draft candidate with an incompatible same-name `erasure_cascade_targets(parent_id, derived_id)` schema. Live GitHub read-back on 2026-11-29 confirms PR #506 is a separate OPEN / Draft / unmerged documentation proposal (head `ce000cd016a220d254459b95aabe9910065baeaa`, base `main@78088e029b86d8f923178d19e9cecabd650a4f61`); it is not part of current main or this reconciliation.
- The historical independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved; names/logs are unavailable and that discrepancy was not rerun. No local runtime suite/pytest was run. Hosted PR CI run [46247443676](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46247443676) on the initial PR head executed 2,757 passed, 13 skipped, 2 failed with 100% coverage in each Python version; failures were documentation assertions for the README `<360`-line bound and immutable localization checkpoint, plus `docs-status` missing the exact historical D2 marker. The README, D2 marker and metadata are corrected; documentation helpers now separately require the historical SHA and current overlay and explicitly target historical D4/D5 headings. No CI workflow, tests, runtime code or security gate was changed; no assertion was removed or weakened. No Docker, LLM/API or real-user data was used.
- Hosted PR CI run [46248647134](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46248647134) on exact head `9dbd20add38ea4161152eede756316c78a394b56` passed 7/9 jobs; only Python 3.11 and 3.12 jobs failed the same immutable `full_parity_current_locales` baseline assertion. Each had 2,758 passed, 13 skipped, one failed, and 100% coverage. The current in-progress arrays had been placed in that historical top-level field; the manifest now restores all pre-#519 documentation fields and keeps current state in the additive `post_519_reconciliation` overlay. No tests or runtime code were changed, and no local pytest/runtime suite was run.
- The manifest preserves the pre-#519 top-level localization baseline from merged `main`; current post-#519 `IN_PROGRESS` arrays and D1 scope live under `post_519_reconciliation`. The validator asserts both layers separately, distinguishes hosted CI execution from the absence of a local runtime suite, and points D4/D5 checks at explicitly historical ledger headings. No assertion was removed or weakened.
- At this checkpoint [PR #520](https://github.com/velantrian/velantrim-exocortex-crystal/pull/520) was open and unmerged in Draft. GitHub provides the live publication status, exact head and hosted CI.
- Documentation checkers retain their historical source assertions and separately validate the current reconciliation overlay and local links. The reconciliation records documentation evidence only.

### Publication and editorial review

The follow-up decouples the live publication status of PR #520 from editorial review of the English source and nine locale packs. Review remains `IN_PROGRESS`; native-speaker review and Arabic RTL rendering are pending. Earlier checkpoints remain historical.

## 2026-11-27 — Post-merge reconciliation (documentation only)

- #507 merged `27fff55f69f7b76b3d41ad92ebc1b883be526653`; #505 closed. #512 merged `3b9ada90490c715c120e58164f1091dd6df9e780`; #513 merged `de0a425fd7e6eb2c65d8a98ff41c94125faffc42`; #511 merged `78088e029b86d8f923178d19e9cecabd650a4f61`.
- Existing exact-main CI [45327666846](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/45327666846): 9/9 successful. Older draft/pending labels below describe their historical time, not live status.
- #504 remains open; #516 is an independent draft for cascade wording. No runtime or authority change in this documentation work.

## 2026-11-28 — Issue #504 confirmed lineage and cascade erasure · candidate

- Base: `main@d511793fa6750fb7afcf0703bd279a5c3294017f`; branch
  `fix/crystal-issue-504-lineage-cascade`. The candidate is not merged or production
  truth; exact publication and hosted-check status are resolved from the live PR.
- Decision: one authenticated curator operation (`POST /review/supersede`) explicitly
  confirms a single source dependency. Store content-free IDs in SQLite `fact_lineage`;
  keep ordinary conflict `SUPERSEDE` independent, and keep lineage recording separate
  from L3 admission/projection. Multiple sources and other producer paths are deferred.
- Alternatives rejected: infer causality from conflict disposition or text/metadata;
  rely only on manual `record_derivation()`; keep lineage solely in graph edges. See
  `docs/design/ISSUE_504_CONFIRMED_LINEAGE.md` for rationale and boundaries.
- Crash/lineage hardening: schema v7 snapshots legacy L3-only cascade targets before
  source-node deletion; repeat ingest cannot assign lineage retroactively to an
  independent row; and the existing curator decision journal atomically saves the
  operation, ESM transitions, optional lineage, audit, and idempotent L3 projection
  intent. Physical L3 projection remains separate, resumable work.
- Admission race hardening: curator staging captures the candidate revision placed in
  the Guardian/TruthGate snapshot, rechecks it after both gates, and passes that exact
  revision as the journal CAS. An intervening claim/field edit is rejected without
  promotion, lineage, or a successful decision.
- Projection/erasure race hardening: projection holds `_FACTS_WRITE_LOCK` and SQLite
  `BEGIN IMMEDIATE` from participant/tombstone validation through graph writes, matching
  the erasure fence; the decision completion write occurs after release. A synthetic
  barrier test verifies concurrent cascade erasure waits and then removes all projected
  nodes and edges.
- Local Python 3.12.3 full gate (2026-11-29): `2759 passed, 13 skipped, 42 warnings`;
  `13,778` statements, 0 missed, 100.00% coverage. The first full run had 2755 passed,
  13 skipped and one missed statement (`core/erasure.py:79`, 99.99%); a parameterized
  synthetic test for tombstoned source and derived endpoints was added before the final
  complete rerun passed. The final rerun includes two additional regressions: an
  erasure-first legacy-edge race and curator projection recovery/retry from a fresh
  Python process using the same durable SQLite stores. Focused Issue 504 + API run:
  82 passed, 3 warnings. The three
  acceptance scenarios reran explicitly (repeat-ingest lineage, interrupted cascade /
  reopen, and legacy target snapshot followed by cascade): 3 passed.
- The legacy graph-only `record_derivation()` path shares the projection/erasure fence
  and refuses to add an edge if either endpoint has a tombstone. Barrier-controlled tests
  cover writer-first cascade capture and erasure-first late-write rejection; the separate
  endpoint test covers erased source and derived IDs. Curator projection recovery is now
  exercised by a fresh Python subprocess that drains the journal and retries the same
  operation without duplicating its audit/lineage. There is still no process-level
  concurrent-race regression; SQLite `BEGIN IMMEDIATE` supplies the intended cross-process
  fence.
- Ruff, docs-status, all D1–D5 checkers, Ring Zero (7/7), JSONL integrity (63 chunks),
  22-case evaluation, Bandit, and pip-audit passed. Hosted CI on the published head is
  pending; Gitleaks, Python 3.11 and Docker were unavailable locally.
- All regression data is synthetic. User-reported independent acceptance remains
  unresolved: 142 passed, 3 additional scenarios failed, but names/logs were unavailable.
- Documentation impact: `GITHUB_AND_NOTION` (privacy/erasure and authority contract).
  No localized GDPR file exists; no translation refresh, merged status, `TEST_REPORT`,
  or machine implementation-manifest advancement is claimed. Current-main `STATUS` /
  manifest records are intentionally untouched. The Project Hub sync is additive and
  preserves the older PR #518 history.
- Issue #504 remains open unless the PR is merged; this task does not merge or close it.
  Draft PR #518 is a distinct older-base recovery proposal that also changes
  `core/erasure.py` and declares `erasure_cascade_targets(parent_id, derived_id)`.
  This candidate declares the same table name with `source_fact_id`,
  `dependent_fact_id`, and `captured_at`; `CREATE TABLE IF NOT EXISTS` cannot reconcile
  the schemas. Coordinate a schema unification/migration before merging either change.

## 2026-11-24 — Restricted repeat ingest refused; #505 restrict probe restored · draft PR

- Base: `main@3b9ada9` (after #512). Both items come from an independent review of #512.
- `core/ingest.py`: refuse a restricted prior fact with `IngestError("RESTRICTED")` before any
  write. New `tests/test_ingest_restricted.py` (5 tests, all fail without the guard):
  auto-id repeat for Validated and Observed, explicit-id update, HTTP 422 without the record,
  and ordinary duplicate handling after the restriction is lifted.
- `tests/test_l0_cross_process_restrict.py`: the probe `result is cached` became always false
  after #512 (get_fact returns a copy), so its assertion no longer caught a stale L0 read. It
  now checks that the cached entry stayed in place and equals the returned record. With L0
  revalidation disabled as a mutant, the test fails on this assertion.
- Local evidence: full suite 2687 passed, 13 skipped, coverage 100%; ruff clean; Ring Zero
  mutation gate passed. Hosted CI pending.

## 2026-11-23 — L0 record ownership and `_db()` close on schema failure · draft PR

- Base: `main@acb0a03`. Found in code review (no exploit run): `get_fact()` handed out
  the cached L0 object; `store_fact()` cached the caller's metadata dict; `_db()` could
  leak a connection when `_ensure_schema()` raised.
- Change: `copy.deepcopy` at the L0 boundaries (`store_fact` input metadata,
  `return_persisted` snapshot, both `get_fact` return paths); `_ensure_schema()` moved
  inside the `try/finally` of `_db()`. No schema, dependency or contract change beyond
  "callers get their own copy".
- Tests: new `tests/test_l0_isolation_and_db_close.py`. Five tests in
  `tests/test_l0_cross_process_erasure.py` detected an L0 hit by object identity
  (`_L0[id] is fact`), which depended on the aliasing being fixed; they now detect it as
  "the cached entry stayed in place and the returned record equals it". The #505
  revalidation assertions are unchanged.
- Local evidence: full suite 2681 passed, 13 skipped, coverage 100%; ruff clean; Ring Zero
  mutation gate passed. Hosted CI pending.

## 2026-11-12 — Cross-process L0 after erasure (#505) · PR #507

- Base: `main@ba8e84a4f8f24bdb816ea8fb89485f1dedccd0a3`. Reproduced with separate
  OS processes on isolated SQLite storage: after `python -m core.cli erase` in one
  process, an already-running reader kept returning the erased fact through
  `memory.get_fact()`, MCP `get_fact` and HTTP `GET /review/item/{id}` until
  restart; MCP `search`, strict `ask` (CLI/HTTP) did not.
- `get_fact()` now reads the shared L1 row on every call (one primary-key
  lookup, no decryption) and serves the L0 record only if that raw row is
  identical to the row the record was built from; otherwise L1 decides. A first
  `created_at`-only check (local commit `fc2637f`) still served stale data when a
  row was re-created under the same `fact_id` with an identical `created_at`
  (controlled-clock test). No new queue, tombstone read, schema or dependency;
  the re-ingest-after-erasure contract is unchanged.
- Side effect, flagged for review: the same check also makes another process's
  same-row updates (for example GDPR Art. 18 restriction) visible without
  restart. Three CAS tests (two `update_fact()` tests in `tests/test_memory.py`,
  one `review.approve()` test in `tests/test_review.py`) that used a stale L0
  entry to simulate an in-flight read now inject that snapshot explicitly;
  `tests/test_cross_process_write_races.py` adds the same races with a real
  second OS process as the concurrent writer.
- Restriction is an additional verified effect, not a full resolution of
  restriction issues: `tests/test_l0_cross_process_restrict.py` (fails on base,
  passes with the fix) checks a running reader after `python -m core.cli restrict`
  through `memory.get_fact()`, MCP `get_fact`/`search`, strict `ask` (in-process,
  HTTP, fresh CLI), HTTP `GET /review/item/{id}` and `GET /evidence/{id}`, plus an
  independent MCP-only reader whose first post-restrict read meets its own
  warmed L0. Not verified: CanonicalView beyond strict ask, export paths, the
  Neo4j/Ladybug/PostgreSQL backends, restriction with field encryption on.
- Limits: a read whose L1 lookup completes before the erasure commits may still
  return the fact (ordinary linearization). #504 (derived records) is out of scope.
- Regression: `tests/test_l0_cross_process_erasure.py` (fails on base, passes with
  the fix). Documentation impact: `GITHUB_AND_NOTION` (privacy-relevant erasure
  behaviour with material trade-offs: per-read SQLite cost and L1 availability).
  Notion record (safe title): "Crystal #505 — межпроцессный кэш L0: решение и
  проверка"; checked against `docs/DOCUMENTATION_SYNC_PROTOCOL.md` §6 (all 12
  sections present). Notion synchronization: `SYNCED` (as of 2026-11-14,
  pre-merge; after merge the record still needs the merge SHA and final CI per §5
  "After merge").
- Point-in-time status (as of 2026-11-14, head
  `1c2d83b9e901a02ba8ef87a19fddfdaccf190526`): branch `fix/505-l0-stale-after-erase`
  published; PR #507 open as draft, not merged; hosted CI passed all 9 required checks
  on that head. This status is historical; resolve the current PR/merge state live on
  GitHub. Risk entry: `docs/ai/KNOWN_RISKS.md` (2026-11-13); `GDPR.md` (Art. 17 row
  and the process-local L0 note) describes behaviour with and without the #505 fix.

## 2026-10-28 — Receipt evidence drift and reproducible demo

- Base: `main@c5b180f4abc308c145185e78bcea05a89ca76720`.
- Replay now compares fields actually sealed in each evidence span; it does not
  accept a changed source digest merely because its evidence ID survives.
- New regressions cover each sealed field with signed/unsigned receipts and
  strict/default replay, optional legacy fields, and mixed missing/changed spans.
- Updated demo distinguishes USER_CLAIMED refusal from a fresh source-import
  success path. Security wording states the L1-only field-encryption boundary
  and the need to inspect the JSON `verified` verdict in automation.
- Documentation impact: `GITHUB_ONLY`, a bounded correction to existing replay
  and demonstration contracts; no new module, admission authority, grant scope,
  production activation or dependency. Historical test/checkpoint counts stay
  unchanged. PR/CI evidence must be read from the proposed change's actual head.

## 2026-10-20 — Human introduction and completed NLnet synchronization

- Base: `main@6fab6a10bf4cead9118ed11e49f6bcc9fd2a36ed`, after merged PR #496.
  Post-merge CI `39418258927` succeeded in all nine jobs. The parallel unsubmitted
  funding repair was superseded by this merged work; it is not reapplied.
- Completed `HOFF-20261020-01` in the Crystal Project Hub and dated NLnet decision
  page, including exact merge/CI evidence. Both Notion records were read back.
- Add two short paragraphs to English and nine localized root READMEs: human
  motivation first, then an old-approval-note example before the diagrams.
  Expand the explanation in `docs/OVERVIEW.md`. The complete AI-partner ambition
  stays distinct from Crystal's memory/evidence contribution.
- Move the English README/overview funding notice beside their existing funding
  discussion. Preserve the outcome, all section headings, diagrams, tables,
  commands, implementation boundaries and technical translation provenance.
- Documentation impact: `GITHUB_AND_NOTION`. Runtime, tests, funding decision,
  private personal-memory repository and original grant submission are unchanged.
  The README follow-up remains proposed until its own PR merges; no new runtime
  checkpoint or independent review is claimed.

## 2026-10-20 — NLnet final-outcome reconciliation · DRAFT

- Authorized scope: one grant-status correction from live `main@6660210b65ff99362a16a7290d03b3f769b08cf0`; no runtime, architecture or other repository changes.
- User-provided final outcome: `NOT_SELECTED / NOT_AWARDED`, decision date `2026-10-09`. Submission history stays `submitted=true`; current review is `under_review=false`; `awarded=false` and `budget_changed=false` remain unchanged.
- Current English/public/AI surfaces and affected current grant assertions across all nine locales are reconciled. Historical translation source SHAs and D1–D5 checkpoints remain provenance, not newly certified full-source parity. This update certifies only the changed grant information.
- Existing grant consumers/checkers and pytest expectations are adapted; regression coverage rejects reopened review, incorrect final decision/date and stale current grant assertions. Architectural, provenance and security gates are retained.
- Historical archives, frozen evaluation/research/architecture contracts, RC-10 preregistration, original application/planning evidence and control SHAs are intentionally preserved. Their dated review status is not the current outcome.
- Documentation impact: `GITHUB_AND_NOTION`; Notion access: `UNAVAILABLE`; synchronization: `HANDOFF_REQUIRED`. No Notion or private correspondence was accessed or published. See the pending NLnet hand-off.
- Exact proposed head, complete changed-file list and executed check results belong to the single Draft PR and its CI; no merge, updated runtime checkpoint, funded delivery or new workstream is claimed here.

## 2026-08-16 — Outbox auto-backend restart continuity (#434 / PR #433)

- Live starting point: `main@5e008af09f03750c6811ac4b6fdb147ad463fd78`; the audit first traced `core.queue` selection, enqueue and `drain_l3_outbox()` without changing runtime behavior.
- Reproduction was frozen before repair at commit `d79ea81099430b218e947c144c06d3b00a4263be`, CI `31967243107`. Python 3.11 produced exactly the two new failures: Redis→SQLite and SQLite→Redis both made the previously persisted pending item invisible to the newly selected queue; result `2 failed / 2268 passed / 13 skipped`, 100% measured line coverage.
- Violated invariant: a known L3 recovery obligation must not become silently unreachable from the standard Outbox recovery surface merely because environment-selected `VELANTRIM_QUEUE_BACKEND=auto` changes backend family after restart.
- Selected bounded repair: persist the first **environment-selected auto** backend family (`redis` or `sqlite`) in a non-secret local marker at `VELANTRIM_QUEUE_PROFILE_PATH`; later restarts honor that family instead of re-probing a different backend.
- Fail-closed behavior: locked Redis becoming unavailable now surfaces construction failure; it does not silently fall back to an empty SQLite queue. Locked SQLite remains SQLite even when Redis later appears, so existing SQLite pending work stays visible.
- Programmatic `get_outbox_queue(backend=...)` remains a fresh uncached one-off path and does not read/write the persistent auto marker. Profile creation is lock-protected/atomic; concurrent first-selection disagreement is rejected.
- Explicit limitations: the marker stores backend family only, never Redis credentials/URL or queue content. This is not queue federation, migration, dual-read/write, locator identity, distributed coordination or exactly-once proof.
- Documentation impact: English authoritative/current-truth surfaces only; localized documentation is deliberately untouched. `docs/STATUS.md` and `docs/ai/KNOWN_RISKS.md` record the bounded recovery truth.
- Issue #432 server-side governance remains separate. Reader/RRTIC, Canon, Guardian, TruthGate, PostgreSQL/pgvector and grant authority are unchanged.
- Final acceptance still requires green full CI on the exact final PR head, 0 unresolved review threads, required Notion synchronization, guarded merge, signed new `main`, exact post-merge CI and issue closure. Independent review/approval is not claimed unless it actually occurs.

## 2026-08-15 — Legacy exact-normalized ingest compatibility (#165 / PR #431)

- Live starting point: signed `main@e2c557c07f23bc695bd58a70138421cccc3b5764`, `verified=true`, `reason=valid`, after audit-remediation PR #430 and post-merge CI `31902827194` SUCCESS.
- Problem: pre-normalization historical `ing:*` facts use raw-text MD5 ids. The old compatibility fallback could reuse them only when a later utterance was byte-identical, so casing/whitespace variants could create a second normalized-id fact.
- Selected design: a **persistent derived/rebuildable normalized-ingest compatibility index**, rather than a one-time historical fact-ID re-key/merge migration. This avoids coordinated rewriting of L1/L3/evidence/provenance/import-session/audit references.
- Identity contract remains exact and deterministic only: `NFC → trim → collapse internal whitespace → casefold`. `exact normalized equality != semantic identity`.
- Resolution order: an existing current normalized `fact_id` wins; otherwise an already-`Validated` historical `ing:*` row may be selected by exact normalized equality; the byte-identical raw-id fallback remains for pending/non-Validated legacy rows.
- Historical collisions are preserved rather than merged. If multiple legacy rows already share one normalized identity, future occurrence-only hits route deterministically to the oldest `created_at`, then `fact_id`.
- Explicit custom `fact_id` ingestion bypasses the compatibility resolver. Duplicate behavior remains occurrence-only: no reinforce, confidence change, ESM promotion, corroboration or Canon shortcut.
- Import dry-run uses the same resolver in read-only mode and does not create/backfill the compatibility table. Full erasure removes the derived mapping; mapping existence is not treated as proof of Canon/personal data.
- Adversarial tests cover cross-case/whitespace legacy variants, current-id precedence, preserved collisions, custom-id isolation, non-Validated isolation, pending raw fallback, dry-run/live parity, write-free preview, erasure cleanup and unchanged occurrence-only semantics.
- Documentation impact: English authoritative/current-truth surfaces only. Localized documentation is deliberately untouched and remains a separate maintainer-controlled parity task.
- Authority/non-goals: no semantic or near-duplicate matcher, Reader semantic/hybrid runtime, NLI/CrossEncoder/LLM judge, FTS/ANN/vector DB, PostgreSQL/pgvector activation, EPIS runtime, cross-project bridge or new authority owner.
- PR #431 remains subject to final exact-head CI, review/thread gate, guarded squash merge, post-merge CI and existing Notion-surface reconciliation. Independent review/approval is not claimed unless actually obtained.

## 2026-08-14 — Mentaury External Labs boundary reconciliation · DRAFT

- Live starting point: signed `main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883`, signature `verified=true` / `reason=valid`.
- Scope is documentation/research-boundary reconciliation only: no `core/**`, Canon, TruthGate, Guardian, schema, runtime wiring, grant deliverable, capability or production-authority change.
- Finding: Crystal's ecosystem map was safe but described Mentaury mainly as identity research; the External Labs Truth Ledger artifact and private External Labs history still used the older `Standalone Memory-Centered Cognitive Sandbox` framing as if it were current.
- Decision: current Mentaury cognition / digital-individuality ownership belongs to the independent `velantrim-mentaury-soul` project. Crystal retains only its evidence/trust boundary and historical research provenance.
- Public boundary: `Crystal evidence / claims / Receipts ≠ Mentaury belief / identity / M3`; `Mentaury research result ≠ Crystal Canon / evidence / runtime authority`; `shared vocabulary ≠ shared architecture`.
- Historical External Labs contracts are preserved, not deleted. The old Truth Ledger P0 candidate is explicitly marked historical and remains a failed/unaccepted candidate unless its own historical acceptance gate is independently satisfied.
- Any future Crystal ↔ Mentaury adapter requires separate ownership, interface contract, privacy/consent/erasure review, deterministic tests, read-only/shadow evaluation, rollback and explicit approval.
- Documentation impact: `GITHUB_AND_NOTION`. Notion targets synchronized in this work cycle: `📚Velantrim External Labs🔬` and `📜 Velantrim & Mentaury — Detailed Worklog / Architecture Narrative 🧠🔬`.
- GitHub candidate branch: `agent/reconcile-mentaury-external-labs-boundary`; exact PR/head and CI evidence must be recorded before merge. No green-CI or merge claim is made in this entry yet.

## 2026-08-13 — Reader Retrieval Evaluation Surface v2 (#384 / PR #385)

- Live starting point: signed `main@e824556f304143cdb8403f44a7b020a528e63291`, signature `verified=true` / `reason=valid`, push CI `31670811115` 9/9.
- Scope is evaluation/research only: no `core/**`, model dependency/download, semantic/hybrid comparator execution, FTS/ANN/vector runtime, PostgreSQL/pgvector activation or authority change.
- Surface: 24 queries × 6 candidates; 12 primary strata ×2; 144/144 explicit qrels; exactly 2 useful + 2 hard-negative + 2 neutral judgments per query; K=5.
- Codex review found material pre-freeze defects and they were corrected before merge: qrel-position leakage through candidate IDs; incompatible refund-scope and cache-scope review-class inconsistencies; Precision@5 rewarding unfilled ranks; unverified composite surface digest; missing index-identity/privacy requirements; stale agent/status compatibility markers.
- Candidate identity is content-derived and **label-independent**: `v2-c- + first16(sha256(pool_id + NUL + proposition))`; candidate rows sort by `(pool_id, candidate_id)`, not qrel class.
- `v2-q04` “refund at any time after delivery” is `USEFUL_CANDIDATE / POSSIBLE_CONTRADICTION`.
- `v2-q23` “cache is cleared whenever the user logs out” is `USEFUL_CANDIDATE / POSSIBLE_CONTRADICTION` relative to the secure-mode condition. This second reclassification changes qrel/surface identity but not RC-9 ranking metrics.
- Final surface SHA-256: `753cc550bc5fc47697aa6d7b1cda294bf11abaa08d515816e5e1db59eb526cdd`.
- Component SHA-256: queries `13dc860a364949932b23ed006eedf9416c345e1b00718c1beaa276f49fb64f47`; candidates `86d4db3bfea311e855889d4b14ac33b1b01010a773763710e387a3823d77d108`; qrels `34f2a30a4b6f7cdb058537920781683819d88d908e95905c41569aef06e26a11`.
- Unchanged RC-9 final v2 control at K=5: 42/48 useful; Recall `0.875000`; fixed-slot Precision `0.350000`; judged precision-over-returned `0.355932`; MRR `0.857639`; hard negatives 38/48 (`0.791667`); any-useful-query `1.000000`; all-useful-query `0.750000`.
- Classification: `LEXICAL_CONTROL_EXPOSES_MULTI_STRATUM_GAPS`. These are retrieval measurements, not semantic truth, identity or evidence-admission accuracy.
- Future comparator gate remains pre-result and additive to the unchanged historical RC-10 screen. It requires exact backend/model/dependency/index identity or explicit no-index, privacy review, no `auto`, no query-time network, no external source-text transmission, repeatability/resource observation and zero authority violations.
- Passing both gates means only `ELIGIBLE_FOR_ARCHITECTURE_REVIEW_ONLY`; `comparison pass != runtime authorization`.
- Historical RC-8/RC-9/RC-10 artifacts remain byte-identical. Documentation impact: `GITHUB_AND_NOTION`; only the three existing Crystal Notion pages may be synchronized after guarded merge + signed main + green exact post-merge CI.
- Stop after #384 completion. A **model-backed comparator** is a separate future milestone.

## 2026-08-13 — Post-RC-10 reassessment (#382 / PR #383)

- Guarded squash merge produced signed `main@e824556f304143cdb8403f44a7b020a528e63291`; post-merge CI `31670811115` was 9/9 successful.
- Issue #377 was closed completed as stale RC-10 preregistration bookkeeping only.
- Decision: `measured retrieval-quality gap != measured scaling gap`; FTS/ANN/server infrastructure was not justified as the next Reader mechanism.
- Selected next bounded milestone: stronger pre-frozen Evaluation Surface v2 with unchanged RC-9 reproduction before any model-backed comparator result.

## 2026-08-12 — Reader RC-10 preregistration (#377 / PR #378)

RC-10 froze a future comparison gate before results and explicitly executed no semantic/hybrid comparator. Passing means stronger evaluation / architecture-review eligibility only.

## 2026-08-12 — Reader RC-9 lexical discovery (#375 / PR #376)

Signed merge `f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61`; exact-head CI `31593097846` and post-merge CI `31594027040` were 9/9. Historical K=5 result: Recall `0.937500`, Precision `0.187500`, MRR `0.895833`, paired hard-negative rate `1.000000`, 15/16 useful hits and 4/4 hard-negative hits. Classification: `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

## Historical retained evidence

Earlier RC-0..RC-8, storage, localization and grant-reconciliation entries remain available in Git history and their signed/CI evidence remains preserved in status and architecture records.


## 2026-10-18 — PR #493 bounded completeness review

Reviewed the derived normalized-ingest index generation/completeness protocol and its write-side hooks; see `docs/NORMALIZED_INGEST_INDEX.md`. Replaced fixed-name SQL f-strings with literal SQL while retaining bound data parameters, so Bandit can verify the same static boundary without suppressions.

Local Python 3.12 validation with repository development dependencies: 2,453 passed / 13 skipped, 100.00% coverage (13,074 statements); focused identity/index tests 55 passed; prescribed Ruff scope and focused Bandit passed. These local results are not a hosted-CI or production claim. Exact published head/CI are recorded in PR #493. Authority ownership and runtime authorization do not change. Documentation impact: GITHUB_ONLY (existing internal derived-cache implementation and review evidence).
