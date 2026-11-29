# 🗺️ Crystal Component Map for Agents

**NLnet decision (2026-10-09):** `NOT_SELECTED / NOT_AWARDED`; review completed. Submission remains recorded; no award, approved budget or payment commitment.


Use this map to choose the smallest relevant inspection surface. GitHub merged `main`, executable tests and exact CI are implementation authority.

## 1. Claims / admission / storage

**Start:** `core/memory.py`, `core/l3_graph.py`, `core/truth_gate.py`, `core/pipeline.py`, `core/backend_profiles.py`.

SQLite remains the active ordinary local-first profile. PostgreSQL/pgvector remains an inactive `active=false` import/equivalence target. Backend availability must not silently select another store.

Cross-process L0 revalidation (#505, PR #507; present only in versions containing that fix): `core/memory.py` `get_fact()` / `_L0_ROWS` with
- `tests/test_l0_cross_process_erasure.py` — erase in another OS process, same-process revalidation, re-creation after erase (including identical `created_at`);
- `tests/test_l0_cross_process_restrict.py` — restriction committed by another OS process, as seen by a running reader through `memory.get_fact()`, MCP, strict ask and HTTP review/evidence paths;
- `tests/test_cross_process_write_races.py` — `update_fact()` revision CAS and `review.approve()` against a write committed by a real second process.

### Merged PR #519 lineage path — current bounded scope; proposal details are historical

PR #519 merged into `main@b663aa8eeb78569337b2353f0462fe230ea913cf` and closed Issue #504. Current main contains the bounded implementation summarized in [`docs/STATUS.md`](../STATUS.md): content-free SQLite schema v7, one explicitly confirmed source on the authenticated curator supersede path, and resumable cascade recovery. This does not prove lineage coverage for every producer, multi-source lineage, distributed atomicity/exactly-once, global copy deletion, or legal/GDPR compliance. The branch-specific descriptions and local test counts below are historical evidence, not test results from this documentation reconciliation; exact live PR/CI state remains authoritative.

The original candidate branch was `fix/crystal-issue-504-lineage-cascade`, based on
`d511793fa6750fb7afcf0703bd279a5c3294017f`; its accepted bounded behavior was later
merged through PR #519. PR #518 is still a separate conflicting Draft candidate; do
not combine its alternate same-name erasure-target schema without reviewed migration
and unification.

- `core/conflict_surfaces.py` — authenticated `POST /review/supersede` request contract and principal dependency.
- `core/curator_runtime.py` — capability/scope checks, principal-derived actor, source preconditions, and dispatch to `core.review.supersede()`.
- `core/review.py`, `core/review_decision_store.py`, `core/review_projection.py` — resumable supersede operation, candidate-revision CAS tied to the exact Guardian/TruthGate snapshot, atomic SQLite decision/audit/lineage/projection-intent journal, and idempotent physical graph projection/retry. Projection holds the shared memory write lock and SQLite reservation from participant validation through graph writes so it serializes with erasure; journal completion is recorded after releasing the fence.
- `core/memory.py` — content-free SQLite `fact_lineage`, immutable one-source binding, schema v7 legacy cascade-target snapshot, lookup, and durable descendants; `core/ingest.py` prevents late lineage assignment on repeat ingest.
- `core/l3_graph.py`, `core/erasure.py`, `core/queue.py`, `core/pipeline.py` — legacy L3 target capture before node deletion, durable cascade traversal/outbox intent, versioned recovery work, and a fenced legacy `record_derivation()` path that rejects tombstoned endpoints.
- `tests/test_issue504.py`, `tests/test_erasure.py`, `tests/test_api.py`, `tests/test_conflict_surfaces.py`, `tests/test_l3_graph.py` — schema/migration, retry/conflict, authorization, endpoint, cascade, tombstoned legacy endpoints, and failure-boundary coverage; `test_issue504_curator_projection_resumes_in_fresh_process` drains and retries the journal after a real child-process restart.
- [`docs/design/ISSUE_504_CONFIRMED_LINEAGE.md`](../design/ISSUE_504_CONFIRMED_LINEAGE.md) — proposed contract, alternatives, limitations, and recorded evidence.

Only the authenticated, explicitly confirmed single-source supersede path registers new producer lineage. Ordinary conflict `SUPERSEDE` is not causal confirmation; lineage does not grant admission or Canon authority. Other producer paths and multi-source policy remain out of scope. The review decision journal atomically persists the operation, audit, L1 transitions, lineage and graph projection intent; the graph write is a separate retryable transaction, now tested across a real fresh-process restart. Synthetic regressions include a claim edit during Guardian, curator projection/erasure barriers, both legacy writer/erasure thread orderings, and refusal to write when either legacy endpoint is tombstoned. Cross-process race serialization is provided by SQLite `BEGIN IMMEDIATE`, but there is no dedicated process-level concurrent-race test. Draft PR #518 also addresses interrupted-cascade recovery and overlaps `core/erasure.py`; it declares `erasure_cascade_targets(parent_id, derived_id)`, while this candidate uses the same name with `source_fact_id`, `dependent_fact_id`, and `captured_at`. The schemas require migration/unification before integration or merge.

## 2. Read/query and admitted-memory retrieval

**Start:** `core/canonical_view.py`, `core/trust_snapshot.py`, `core/query_pipeline.py`, `core/embedding.py`, `core/legacy_retrieval.py`, `core/rrf.py`.

```text
retrieval rank != truth
similarity != identity
ranking != epistemic authority
```

These admitted-memory utilities are not automatic PRE-ADMISSION Reader identity authority.

## 3. Reader RC-1..RC-5

**Start:**
- `core/reader_core.py` / `tests/test_reader_core.py`;
- `core/reader_structure.py` / `tests/test_reader_structure.py`;
- `core/reader_passes.py` / `tests/test_reader_passes.py`;
- `core/reader_extraction.py` / `tests/test_reader_extraction.py`;
- `core/reader_relations.py` / `tests/test_reader_relations.py`.

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
```

## 4. Reader RC-6 / RC-7

**Start:** `core/reader_long_context.py`, `core/reader_cross_document.py` and their tests.

RC-7 signed merge `b5541ce504af9002c8d3e2dcfa44ef4c0ead86c1`; post-merge CI `31572918731`.

```text
working-set coverage != comprehension proof
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

## 5. Reader RC-8 / RC-9 / RC-10

**RC-8:** `docs/architecture/READER_RC8_RETRIEVAL_DECISION.md`, `eval/reader_rc8_retrieval_adversarial.jsonl`.

**RC-9:** `core/reader_lexical_discovery.py`, `scripts/bench_reader_rc9_lexical.py`, `eval/reader_rc9_lexical_baseline.json`, `docs/architecture/READER_RC9_LEXICAL_BASELINE.md`; signed merge `f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61`, post-merge CI `31594027040`.

Historical RC-9 classification: `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

**RC-10:** `docs/architecture/READER_RC10_RETRIEVAL_REUSE_PREREGISTRATION.md`, `eval/reader_rc10_retrieval_comparison_preregistration.json`; PR #378 / issue #377 completed. No comparator executed.

```text
candidate discovery != candidate adjudication
comparison pass != runtime authorization
```

## 6. Post-RC-10 reassessment

**Start:** `docs/architecture/READER_POST_RC10_REASSESSMENT.md`, `eval/reader_post_rc10_reassessment.json`; issue #382 / PR #383.

Decision: `measured retrieval-quality gap != measured scaling gap`; Evaluation Surface v2 selected as the next bounded evaluation milestone.

## 7. Reader Retrieval Evaluation Surface v2 — CURRENT EVALUATION EVIDENCE

**Start:**

- `docs/architecture/READER_RETRIEVAL_EVAL_V2.md`;
- `scripts/bench_reader_eval_v2_lexical.py`;
- `eval/reader_retrieval_eval_v2_queries.jsonl`;
- `eval/reader_retrieval_eval_v2_candidates.jsonl`;
- `eval/reader_retrieval_eval_v2_qrels.jsonl`;
- `eval/reader_retrieval_eval_v2_manifest.json`;
- `eval/reader_retrieval_eval_v2_rc9_control.json`;
- `eval/reader_retrieval_eval_v2_future_comparator_gate.json`;
- `tests/test_bench_reader_eval_v2_lexical.py`;
- `tests/test_reader_retrieval_eval_v2_status.py`;
- issue #384 / PR #385.

Final surface: 24 queries, 144 candidates/qrels, judgment coverage `1.0`, opaque content-derived qrel-label-independent candidate IDs, composite SHA-256 `753cc550bc5fc47697aa6d7b1cda294bf11abaa08d515816e5e1db59eb526cdd`.

Reviewed scope conflicts in q04 and q23 are useful `POSSIBLE_CONTRADICTION` candidates. The final q23 review-class correction changes the qrels/surface hash but not the RC-9 ranking metrics.

Unchanged RC-9 final v2 control: 42/48 useful, Recall@5 `0.875000`, fixed-slot Precision@5 `0.350000`, judged precision-over-returned `0.355932`, MRR `0.857639`, 38/48 hard negatives.

The future gate is frozen before model-backed results and requires exact backend/model/dependency/index identity or explicit no-index, privacy review, no `auto`, zero query-time network calls and zero external Reader source-text transmission.

```text
retrieval match != evidence
similarity != identity
candidate discovery != candidate adjudication
comparison pass != runtime authorization
```

No model-backed comparator execution and no semantic/hybrid/vector Reader runtime is added.

## 8. Machine Reader truth

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
reader_core_rc6_long_context_strategy = true
reader_core_rc7_cross_document_links = true
bounded_reader_product_bridge_v0_1 = true   # merged PR #455
reader_file_source_v0_1 = true              # merged PR #457; current main since 2026-08-24
reader_pdf_source_v0_1 = true               # merged PR #458; in main since 2026-08-24
dedicated_reader_core = false
```

### Reader Product Bridge v0.1 — MERGED / IN MAIN

**Start:** `core/reader_product_bridge.py`, `tests/test_reader_product_bridge.py`, `docs/architecture/READER_PRODUCT_BRIDGE_V0_1.md`.

PR #455 merged reviewed head `5636e312305369513ac3541761d339c27c3010b3` as signed merge commit `06e81edc159838b4129b41284d701823ce49cff8`. Final exact-head CI #1787 / run `32643913034` completed 9/9 SUCCESS before merge.

The bridge composes existing RC-1..RC-3 primitives into a foreground product-style run with exactly one `BROAD_READ` and at most one `TARGETED_REREAD`. Remaining session-visible `UNREAD`/`NEEDS_REVIEW` coverage fails closed to `DEGRADED`.

Its boundedness is **pass-bounded orchestration depth**. v0.1 intentionally does not claim a target-count, character, time, token or executor-cost budget; such resource ceilings require a separate reviewed stage.

```text
scheduled != processed
coverage != comprehension proof
Reader product result != evidence admission
Reader product result != Canon
merge != production authorization
```

### Reader File Source Bridge v0.1 — MERGED / IN MAIN

**Start:** `core/reader_file_source.py`, `tests/test_reader_file_source.py`, `docs/architecture/READER_FILE_SOURCE_V0_1.md`.

PR #457 merged reviewed head `e8e54d4f1d448b53bf711a7e029e2b376e174304` as signed merge commit `fea1971ebf2420df8c677a1d0a4c74c18700d095`. Exact-head CI #1793 / run `32679810125` completed 9/9 SUCCESS before merge.

The read-only local-file preparation path supports UTF-8 `.txt` and `.md`, exact source identity, deterministic blank-line paragraph spans, a `DocumentStructuralMap`, `ReaderSession`, and the existing `ReaderProductBridge`. The local file-load ceiling is `2,000,000` bytes.

```text
file text != admitted evidence
paragraph region != claim
WP4 ingest adapter != Reader parser authority
local file load != memory admission
Reader product result != Canon
```

### Reader PDF Source Bridge v0.1 — MERGED / IN MAIN

**Start:** `core/reader_pdf_source.py`, `tests/test_reader_pdf_source.py`, `docs/architecture/READER_PDF_SOURCE_V0_1.md`.

PR #458 merged exact reviewed head `5f3aeed2830966b55605e7a79ef2acc48d94b490` as signed merge commit `ca1d0e2b9b1948c3cb1502a8cd029d82922d0961`. Final pre-merge exact-head CI #1803 / run `32725224598` completed 9/9 SUCCESS; bounded review `5007665602` found no remaining P0/P1 blocker.

The merged Reader PDF path adds local PDF preparation with exact binary SHA-256 identity and page-level structural locators. The exact captured byte snapshot used for identity is also passed to low-level `pypdf`, so the parser does not reopen the path after identity is established. Page count is enforced before page collection materialization/extraction. It uses the optional low-level `pypdf` dependency directly but does not import the WP4 knowledge-ingest adapters. Bounded preparation ceilings cover PDF bytes, page count and extracted characters. Encrypted, image-only, over-limit and extraction-failing PDFs fail closed.

```text
same parser library != same ingest authority
PDF extracted text != admitted evidence
page locator != claim
Reader product result != Canon
merge != production authorization
```

OCR/layout reconstruction, DOCX/EPUB, semantic/model execution, vector retrieval, CLI/API, persistence/background workers and production authorization remain separate stages. No separate post-merge CI is claimed here unless independently observed.

No automatic Reader OCR/multimodal engine, semantic/hybrid/vector Reader runtime, automatic semantic equivalence/entity resolution, durable Reader vector schema or dedicated/full autonomous Reader exists.

## 9. Documentation / grant governance

**Start:** `AGENTS.md`, `docs/DOCUMENTATION_SYNC_PROTOCOL.md`, `docs/STATUS.md`, `docs/IMPLEMENTATION_STATUS.md`, `ROADMAP.md`, `docs/ai/WORK_LOG.md`.

NLnet remains `submitted / not selected / not awarded`. Issues #155, #165 and #214 are historical closed/completed scopes; their semantic scopes remain distinct and do not select current work. Notion is synchronized only after exact post-merge evidence.
