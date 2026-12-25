# ⚠️ Crystal Known Risks and Open Boundaries

## 2026-12-25 — Direct `reconcile.supersede()` residuals

The fix for the missing replacement verdict (merged in #522) does not cover:

- records already written without `truth_status`: they stay unreadable by strict views, and repeating the call raises (`Validated → Validated`). A repair path is still needed.
- L3 unavailable during the call: it raises at the `SUPERSEDED_BY` edge after SQLite has changed; the outbox retry restores the node but not the edge.
- a replacement whose source is not verified (for example user-reported): the old fact is Deprecated and the new one is not strict-grounding, so neither answers.

## 2026-11-29 — Current merged #519 boundaries and unresolved risks (`main@b663aa8eeb78569337b2353f0462fe230ea913cf`)

PR #519 is merged and Issue #504 is closed. Exact-main hosted CI run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) passed 9/9; this is existing GitHub evidence, not a test run in this documentation task. Main now uses SQLite schema v7 with content-free `fact_lineage` and `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage is created only through the supported authenticated curator supersede path after explicit confirmation of one source; ordinary conflict `SUPERSEDE` is not causal proof. Durable lineage and captured legacy L3-only target IDs support bounded cascade recovery.

**Still unresolved:** lineage completeness across all producer paths; multi-source lineage; distributed atomicity/exactly-once; erasure from backups, exports, remote/provider copies or independent stores; legal/GDPR compliance; automatic re-formation/re-ingest. Recovery is not new admission. Draft PR #518 still declares the same table name with `(parent_id, derived_id)`, incompatible with merged columns; do not combine it without a reviewed migration/unification. The user-reported independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved because logs/scenario names are unavailable; it was not rerun here. Documentation translation statuses are `IN_PROGRESS` for editorial review; native-speaker certification and Arabic RTL rendering are pending.

## 2026-11-29 — Historical Issue #504 lineage candidate (main@d511793fa6750fb7afcf0703bd279a5c3294017f; pre-#519 merge)

**Historical status at the recorded base:** Issue #504 was open on `main@d511793fa6750fb7afcf0703bd279a5c3294017f`; the candidate was unmerged. The local test and candidate details below describe that pre-#519 snapshot only and are not current-main proof. PR #519 later merged the bounded implementation; current state is recorded in the newer checkpoint above this history.

On the base, cascade erasure can traverse only `DERIVED_FROM` graph edges present when
erasure begins, but ordinary ingestion, Reader and consolidation paths do not register
those edges. Plain erasure removes graph edges, so later cascade cannot reconstruct the
dependency. The candidate adds content-free L1 `fact_lineage` and an authenticated
`POST /review/supersede` path that requires a curator with `RESOLVE_SUPERSEDE` to confirm
whether the fresh replacement depends on the explicitly named source. Ordinary conflict
`SUPERSEDE` does not imply causal dependence. Lineage remains separate from Guardian /
TruthGate admission; one source per derived fact is supported.

Residuals: this does not wire every producer, does not decide multi-source lineage, and
retains content-free ID rows after deletion in this iteration. A previous independent
acceptance result reported by the user was 142 passed and 3 additional scenario failures;
the scenario names/logs were not available to reconcile with this local run. Draft PR #518
separately addresses interrupted-cascade recovery, is based on an older main SHA, and also
modifies `core/erasure.py`; integration/conflict resolution is required before merging
both changes. See [`docs/design/ISSUE_504_CONFIRMED_LINEAGE.md`](../design/ISSUE_504_CONFIRMED_LINEAGE.md).

Follow-up candidate hardening adds an additive SQLite v7 snapshot of legacy L3-only
dependents before graph-node deletion; a later `cascade=True` can consume the saved IDs
after an ordinary erase or restart. Repeat ingest cannot attach lineage retroactively to
an existing independent fact. Authenticated curator supersede uses the existing SQLite
decision journal to commit the operation, both ESM changes, optional lineage, audit proof
and desired graph projection together; physical L3 projection remains separate, retryable
work. The retry reuses the same operation/decision and avoids duplicate supersede
audit/lineage records. Candidate staging compares the revision originally presented to
Guardian/TruthGate.

Curator projection and legacy graph-only `record_derivation()` both serialize against
erasure with the shared process lock and SQLite `BEGIN IMMEDIATE` fence. The legacy writer
checks tombstones for both endpoints before adding its L3 edge. Thread-controlled
regressions cover curator projection versus erasure, both legacy writer/erasure orderings,
and rejection for an erased source or derived endpoint. A separate-process regression
injects a curator L3 projection failure, then drains and retries the same journaled
supersede in a fresh Python process against the same SQLite L1 and file-backed L3 stores.
The SQLite reservation supplies the cross-process fence, but there is no dedicated
process-level concurrent-race test. The graph store is not part of the SQLite transaction,
and distributed atomicity/exactly-once behavior is not claimed.

The separate draft PR #518 declares `erasure_cascade_targets(parent_id, derived_id)`;
this candidate declares the same table name with `source_fact_id`, `dependent_fact_id`,
and `captured_at`. Both use `CREATE TABLE IF NOT EXISTS`, so combining the changes without
a schema migration/unification leaves incompatible columns and is a pre-merge blocker.
The candidate remains unmerged. The user-reported independent result of 142 passed and 3
additional failures remains unreconciled because the scenario names/logs were not supplied.

## 2026-11-24 — Repeat ingest processed restricted facts (GDPR Art. 18) · #513 MERGED; RESIDUAL RACE OPEN

**Status:** the bounded pre-write guard is merged in PR #513 (`de0a425fd7e6eb2c65d8a98ff41c94125faffc42`). The residual race below is not fixed by that merge.

`core/ingest.py` never checked `restricted`. A repeat ingest of a restricted Validated fact
recorded an occurrence and returned the full stored record (HTTP `/ingest` passed it to the
caller); a repeat of a restricted non-Validated fact updated source, confidence and metadata
through `store_fact()`. Fix: ordinary ingest refuses a restricted prior fact with
`IngestError("RESTRICTED")` before any write and returns no record (HTTP 422).

Residual, not closed: the check reads the prior record before the write; a restriction set
between that read and the write is not re-checked inside the write transaction. Other write
paths (`reconcile.*`, `update_fact`) are not covered by this change.

## 2026-11-23 — In-process L0 aliasing and connection leak on schema failure · #512 MERGED

**Status:** bounded fixes merged in PR #512 (`3b9ada90490c715c120e58164f1091dd6df9e780`). The scope limitations below remain.

- L0 aliasing: `memory.get_fact()` returned the very dict held in the process-local L0
  cache (and `store_fact()` cached the caller's own metadata dict; `return_persisted`
  returned a shallow copy). The L0 freshness check compares the raw L1 row, not the
  cached dict, so a caller mutating a returned object (top-level fields such as
  `restricted`, or nested `metadata`) changed later reads in the same process without
  any write. The SQLite row was never changed; other processes were not affected.
  Fix: L0 owns deep copies; every read returns a deep copy.
- `_db()` ran `_ensure_schema(conn)` before the `try/finally` that closes the connection,
  so a schema or migration failure leaked the connection. Fix: schema setup is inside
  the guarded block.
- Covered by `tests/test_l0_isolation_and_db_close.py` (8 of 9 tests fail on the unfixed
  code; the ninth is a control). Not covered: L3 node dicts and other caches; erasure and
  restore durability (separate, larger contract question).

## 2026-11-13 — Cross-process L0 staleness after erasure/restriction (#505) · MITIGATED IN VERSIONS WITH THE #505 FIX; RESIDUAL LIMITATIONS OPEN

**Status:** mitigated only in code versions that contain the #505 fix (PR #507); versions
without it still have this risk. Not fully closed: the residual limitations below remain
open. Whether a given checkout contains the fix must be resolved from its Git history, not
from this register.

Risk in versions without the fix: L0 is a per-process cache. After `python -m core.cli erase` (or
`restrict`) in another process, an already-running reader could keep serving the
erased or restricted fact from its own L0 through `memory.get_fact()`, MCP `get_fact`,
HTTP `GET /review/item/{id}` (and, for restriction, `GET /evidence/{id}`) until restart.

Verified scope in versions with the fix: every `get_fact()` reads the shared L1 (SQLite) row by primary
key and serves the L0 record only if that raw row is identical to the row the record was
built from; otherwise L1 decides. Covered by real OS-process tests
(`tests/test_l0_cross_process_erasure.py`, `tests/test_l0_cross_process_restrict.py`,
`tests/test_cross_process_write_races.py`). This fix does not close every restriction
question; not verified: CanonicalView beyond strict ask, export paths,
Neo4j/Ladybug/PostgreSQL backends, restriction with field encryption on.

Remaining limitations and trade-offs:

- a read already in progress before the erase/restrict commit (its L1 lookup completed
  before the commit) may still return the old snapshot; reads that start after the commit
  see it;
- cost of repeated SQLite access (one VM, indicative only): repeated L0 hit median
  0.27 µs → 260 µs; typical local scenario, 10 facts: strict query +57%, MCP search +53%;
  1000 facts: +2.9% / +1.8%. `_db()` optimization is deliberately not part of the fix;
- availability behaviour change: `get_fact()` now raises when L1/SQLite is unavailable
  (for example `sqlite3.OperationalError`) even if the fact is already in L0.

## Historical 2026-11-27 — Canonical search tombstone / pre-#519 lineage scope

#511 was merged at `78088e029b86d8f923178d19e9cecabd650a4f61`; at that checkpoint `_resolve_canonical_fact()` checked the current erasure marker before fetching the L3 node, and Issue #504 was still open. PR #519 later closed #504 with a bounded explicit-lineage/cascade change, documented in the current overlay above. This does not cover every conflict, evidence, episode or recovery path. Do not treat unmerged #514–#517 as runtime fixes. Further audit hypotheses require reproduction.

## 2026-10-28 — Focused receipt replay hardening

This change compares the source-span fields sealed by a receipt with the current
record, instead of treating an unchanged evidence ID as sufficient. Changed
fields report `evidence_modified`; missing evidence remains `evidence_missing`.
Optional fields absent in older receipts remain compatible. Focused coverage:
`tests/test_receipt_evidence_drift.py`, existing evidence and provenance suites.

Boundaries remain: no automatic external-source re-fetch, no new Canon authority,
and no semantic truth guarantee. Encryption configured through `core.crypto`
covers L1 claim/metadata fields, not every L3/index/export copy; see `SECURITY.md`.
Historical checkpoints below are not advanced by this focused fix.

**NLnet decision (2026-10-09):** `NOT_SELECTED / NOT_AWARDED`; review completed. Submission remains recorded; no award, approved budget or payment commitment.


**Historical status record date:** 2026-08-16\
**Verified retained runtime checkpoint:** `bbd816c09dd39a02e6de6c1014438490572f40f6`  
**Repository HEAD / exact CI / active milestone:** `RESOLVE_LIVE_GITHUB`  
**Current bounded milestone selected by this register:** none

This register is an orientation layer. GitHub `main`, executable tests, exact CI, current issues and accepted architecture contracts remain authoritative. Historical checkpoints below are evidence, not current-HEAD declarations.

Historical Reader compatibility anchor retained for executable preregistration contracts: RC-9 signed merge `f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61`, post-merge CI `31594027040`, and RC-10 preregistration/completion bookkeeping issue `#377`. These markers do not authorize a current workstream; `comparison pass != runtime authorization`.

## ✅ Closed audit finding — migration final recheck is content-bound

The 2026-08-15 audit identified that the logical migration verifier's final unchanged-file check depended on `(device, inode, size, mtime, ctime)`. On filesystems with coarse observable timestamp precision, a same-size rewrite could make that final recheck weaker than the intended fail-closed contract even though the earlier dataset read had already validated SHA-256.

The bounded remediation reuses the existing SHA-256 primitive: the initial safe read now retains a content digest in the verification snapshot and the final recheck performs a bounded safe reread, comparing both file identity and digest. This is integrity hardening only:

- migration bundle schema is unchanged;
- resource ceilings remain bounded;
- migration bundles remain operational evidence, not claim evidence;
- PostgreSQL/pgvector remains inactive;
- no Canon, Guardian or TruthGate authority changes.

## ✅ Closed audit finding — direct ingest uses the existing outbox after L3 failure

Direct `core.ingest.ingest()` and the main query pipeline share the same cross-store limitation: L1/SQLite and physical L3 do not have one transaction. The audit found that direct ingest could commit the ESM transition to `Validated` and then lose the L3 merge without adding a repair record.

The bounded remediation reuses the already-existing outbox. A post-gate direct-ingest L3 merge failure now:

- returns `accepted=false`;
- records a block outcome;
- enqueues the fact for the existing secondary-sync recovery path;
- does not create a second admission or bypass Guardian/TruthGate;
- can be healed by the existing `drain_l3_outbox()` path.

This is recovery parity, not a new recovery subsystem or epistemic authority mechanism.

## ✅ Closed residual risk — legacy normalized exact duplicates can route to historical ids

Issue #165 closed the migration-story gap left after current auto-ingest IDs moved to exact normalized content. Historical pre-normalization `ing:*` rows keep their original fact IDs, but a derived/rebuildable SQLite compatibility index now maps their stored claims to the same NFC → trim → whitespace-collapse → casefold identity used by current auto-ingest.

The closure is deliberately conservative:

- only already-`Validated` historical `ing:*` rows can act as compatibility targets;
- a current normalized `fact_id` wins when it already exists;
- pre-existing legacy collisions remain separate nodes and are not re-keyed or merged;
- if only multiple legacy collisions exist, future exact-normalized occurrences route deterministically to the oldest row, then `fact_id` as tie-breaker;
- duplicate handling remains occurrence-only and never reinforces confidence, promotes ESM state or creates corroboration;
- explicit custom `fact_id` ingestion bypasses this auto-id resolver;
- import dry-run uses the same target-selection rule without creating/backfilling the index;
- full erasure removes the derived mapping, while the mapping itself is never treated as proof that Canon/personal data exists.

Residual boundary: `exact normalized equality != semantic identity`. This does not solve paraphrase, semantic, entity-resolution or near-duplicate matching and does not authorize any such mechanism.

## P1 — PostgreSQL is an inactive migration target, not active runtime

- target remains `active=false` and absent from normal runtime composition;
- no cutover, rollback, dual-write, automatic switching or distributed exactly-once behavior exists;
- endpoint/package/profile changes must never silently select another store;
- no Reader decision, later Reader evaluation, EPIS-001 architecture work, security hardening, audit remediation or #165 exact-dedupe closure activates PostgreSQL/pgvector.

## P1 — Server lifecycle and operational security remain incomplete

- PostgreSQL backup/restore drill, retention and upgrade sequencing remain separate future work;
- production pooling, timeout/retry policy, least-privilege roles and distributed fencing remain future work;
- integration `trust` authentication is test-only;
- production credentials must not enter profiles, bundles, receipts, logs, issues or Notion.

## P1 — Current migration evidence remains bounded

SQLite export/verifier and PostgreSQL import evidence is bounded. It is not an institution-scale throughput proof, production SLO or arbitrary-payload guarantee. Digest-aware final rechecking strengthens integrity but does not prove immutability after verification returns or provide a transactional cutover.

## P1 — Production identity, tenancy and distributed coordination remain external

- curator leases are process-local;
- no bundled production IdP;
- no complete multi-tenant isolation proof;
- network policy, credential rotation and distributed fencing remain deployment responsibilities;
- no distributed exactly-once guarantee.

## P1 — Supply-chain hardening is bounded, not certified

Issue #214 is **COMPLETED / CLOSED**. Its verification-chain work remains historical evidence:

- committed GitHub Action `uses:` references are pinned to reviewed immutable commit SHAs;
- Bandit and pip-audit verification-tool versions are exact in `.github/requirements-security.txt`;
- weekly Dependabot proposals provide an explicit reviewable update path;
- `docs/security/FIXTURE_DATA_MANIFEST.json` conservatively classifies the reviewed data surface;
- the manifest refuses a repository-wide PII-clean claim and records no confirmed secret/PII incident in the bounded reviewed scope.

This does **not** establish supply-chain, security, privacy or GDPR certification. A green dependency/secret scan is evidence for that run only.

## P1 — Reader remains bounded, not autonomous

RC-1 through RC-7 are merged bounded runtime/domain layers. RC-8 through the later comparator, NLI and RRTIC milestones are bounded research/evaluation/architecture work. EPIS-001 is a frozen architecture-only evidence-state contract. `dedicated_reader_core=false` remains the larger capability truth.

Remaining Reader limits include:

- no automatic parser/chunker/OCR/PDF-layout/multimodal engine;
- no automatic model/provider proposition extraction or summarization;
- no persistent Reader corpus index;
- no semantic/hybrid/vector Reader runtime;
- no automatic entity resolution or claim identity;
- no public Reader API/CLI/background worker;
- no automatic evidence admission, contradiction resolution or planner/belief authority;
- no EPIS-001 runtime implementation or authorization.

## P1 — Similarity can create false identity pressure

The core retrieval risk remains epistemic category collapse:

```text
retrieval match          != evidence
similarity               != identity
repetition               != corroboration
cross-document candidate != Canon relation
ranking                  != epistemic authority
candidate discovery      != candidate adjudication
comparison pass          != runtime authorization
```

High lexical/vector similarity can hide decisive differences in negation, modality, quantifiers, temporal scope, jurisdiction, attribution, units, entity identity or conditions. Conversely, useful paraphrases can have low lexical overlap.

RC-9 directly measured this risk: at K=5 all four paired `SAME_TOPIC` / `MERELY_SIMILAR` hard negatives surface, including same-topic/entity collisions and boilerplate overlap. The cross-lingual `rc8-004` pair is missed.

Mitigation remains fail-closed: Reader retrieval returns inspection candidates only; identity/evidence/adjudication fields remain absent.

## P1 — Lexical recall is incomplete

The frozen RC-9 baseline reaches Recall@5 `0.937500` over 16 useful paired cases and MRR `0.895833`. It misses the cross-lingual paraphrase completely. Useful paired hits are 15/16.

This produces `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`. Later frozen comparator/NLI evidence does not authorize semantic/vector runtime work; RRTIC-v1 remains an architecture inspection contract rather than a runtime backend decision.

## P1 — Hard-negative pressure is explicit

RC-9 paired hard-negative rate@5 is `1.000000`: all 4/4 known paired hard negatives are surfaced. This is not hidden by the grant presentation. Later comparator/NLI evaluations remain frozen evidence and do not themselves authorize a Reader runtime mechanism.

## P1 — Existing retrieval machinery is not automatically Reader-safe

Crystal already contains admitted-memory retrieval in `core/embedding.py`, `core/legacy_retrieval.py`, `core/retrieval_config.py`, `core/query_pipeline.py`, `core/rrf.py` and admitted vector/graph composition in `core/pipeline.py`.

Closed #317 / merged PR #321 already implemented a bounded legacy lexical fallback for admitted-memory stores. Reimplementing or wiring that stack directly under a Reader name would create duplicate semantics and authority confusion.

The later Reader research line preserves the same authority separation:

- admitted-memory retrieval must not be wired directly into PRE-ADMISSION Reader;
- embedding comparators are evaluation signals only unless a separate runtime milestone authorizes otherwise;
- automatic backend/model selection is forbidden for qualifying frozen comparisons;
- pure ordering utilities may not promote candidates into evidence or Canon authority.

## P1 — Semantic/vector retrieval remains unauthorized for Reader

Neural embeddings may improve paraphrase/cross-lingual recall, but introduce model/package footprint, version drift, privacy/network questions, hard negatives, ranking instability and index lifecycle complexity.

Frozen comparator/NLI results and RRTIC-v1 do not authorize ANN/vector storage, semantic Reader runtime, PostgreSQL/pgvector activation, automatic identity/adjudication or evidence admission. Passing an evaluation gate would mean only eligibility for stronger evaluation and architecture review, not runtime authorization.

## P1 — SQLite FTS needs capability handling if later selected

SQLite FTS/BM25 scaling is documented, but no current Reader FTS5 virtual-table / `MATCH` implementation exists. A future scaling backend must feature-detect rather than assume FTS5 and must preserve a bounded deterministic fallback.

## P1 — Benchmark misuse could overstate capability

`eval/reader_rc8_retrieval_adversarial.jsonl` is a small synthetic paired contract corpus designed to expose failure classes, not certify production retrieval quality.

RC-9 metrics remain Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, paired hard-negative rate@5 `1.000000`. These are retrieval metrics, not “94% accuracy”, semantic precision, claim-identity accuracy, truth accuracy, contradiction accuracy or evidence-admission correctness. Later v2/comparator/NLI surfaces are likewise bounded research evidence rather than production certification.

## P1 — In-memory O(corpus) RC-9 baseline is not a scale claim

RC-9 intentionally uses a bounded in-memory O(corpus) scorer. Its frozen benchmark is a baseline measurement, not a production-scale indexing or latency/SLO claim.

## P1 — Exact-vs-ANN / semantic runtime remains unselected

The repository has historical exact/vector retrieval mechanisms in admitted-memory paths and frozen semantic comparator evidence in the Reader research line. None of that is a qualifying Reader ANN/vector runtime authorization.

## P1 — Public/grant claim drift requires executable protection

Public/grant surfaces must route volatile repository lifecycle state back to live GitHub rather than treating historical SHAs, closed issues or old localization counts as current truth. Historical compatibility literals may remain only when they are explicitly labeled as historical/non-current.

## ✅ Bounded remediation — Outbox `auto` no longer silently switches backend family after restart

Issue #434 reproduced a real recovery-continuity failure on `main@5e008af09f03750c6811ac4b6fdb147ad463fd78`: pending work persisted in Redis became invisible when a restarted process automatically fell back to SQLite, and pending SQLite work became invisible when Redis later appeared and `auto` switched to it.

The bounded repair keeps the existing Redis/SQLite queue implementations and adds only a non-secret persistent backend-family marker for environment-selected `VELANTRIM_QUEUE_BACKEND=auto`:

- the first automatic selection persists `redis` or `sqlite` at `VELANTRIM_QUEUE_PROFILE_PATH`;
- later restarts honor that backend family rather than probing and silently switching;
- a locked Redis outage fails closed instead of selecting an empty SQLite queue;
- a locked SQLite selection remains SQLite even if Redis later becomes available;
- programmatic `get_outbox_queue(backend=...)` remains an uncached one-off inspection/test path and does not mutate the marker;
- profile creation is lock-protected and atomic, and conflicting concurrent first selections fail closed.

Boundary: the marker stores only backend family, not Redis credentials, URL, queue payloads or a distributed coordination claim. It does not migrate queues, federate backends, dual-read/dual-write, provide distributed exactly-once behavior, or prove continuity after an operator deliberately changes an explicit backend/locator. Final acceptance remains tied to exact-head CI and merge evidence; live GitHub overrides this branch description until merged.

## P2 — Embedder `auto` identity remains environment-sensitive

`VELANTRIM_EMBEDDER=auto` can fall back from sentence-transformers to the hashing embedder, while a persistent-store mismatch is warning-only unless `VELANTRIM_EMBEDDER_STRICT` is enabled. This is a separate operational boundary and is not modified by the Outbox remediation.

For persistent/service deployments, operators should keep model/backend configuration explicit and treat resolved deployment identity as operational state. No distributed exactly-once, model-equivalence or automatic migration claim is implied.

## P2 — Localization parity is separate from English source reconciliation

All nine supported localized Reader-dependent packs were current at the starting checkpoint. The #434 Outbox remediation changes English authoritative/current-truth documentation only. Localized documentation is intentionally not modified here; any later parity work remains a separate maintainer-controlled documentation task.

## Closed residual-scope isolation

- **#165 — CLOSED/completed via PR #431**: exact normalized historical `ing:*` compatibility only; no re-key, merge, near-duplicate or semantic matching.
- **#155 — CLOSED/completed**: EPIS-001 architecture contract only; EPIS runtime remains `NOT IMPLEMENTED / NOT AUTHORIZED`.
- **#214 — CLOSED/completed**: bounded fixture/data and supply-chain verification reproducibility history.

These three historical residual scopes are closed/completed. Their completion does not auto-select another backlog item. Always resolve live GitHub because newer bounded issues/PRs may exist.

## Claim and legal boundaries

- physical L3 is multi-status storage, not strict Canon;
- migration bundles/receipts are operational evidence, not claim evidence;
- retrieval quality cannot override evidence/trust policy;
- exact-normalized compatibility matching is deterministic identity routing only, not semantic evidence or corroboration;
- local-first/offline does not itself prove security or GDPR compliance;
- immutable workflow pins improve reproducibility but do not prove supply-chain security;
- no universal truth, zero hallucinations, AGI, consciousness or production certification is claimed;
- NLnet remains `submitted / not selected / not awarded`; approximate €50,000 planning only.

## Next actions

1. Resolve live GitHub and Notion before selecting a new bounded milestone; this static register does not select one.
2. Do **not** automatically implement EPIS-001 runtime, Reader semantic/hybrid/vector runtime, semantic dedupe, FTS, ANN/vector DB, model/provider wiring or storage/backend activation.
3. Treat the Outbox family lock as recovery continuity for the reproduced `auto` backend-switch defect only; do not inflate it into queue migration, locator identity or distributed exactly-once semantics.
4. Treat future action/tool/dependency updates as reviewable proposals, never automatic trust promotion.
