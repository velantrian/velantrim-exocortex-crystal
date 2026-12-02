# Implementation Status: Crystal vs Future Exo-Cortex Work

**NLnet decision (2026-10-09):** `NOT_SELECTED / NOT_AWARDED`; review completed. Submission remains recorded; no award, approved budget or payment commitment.


**Historical status record date:** 2026-09-07\
**V1 lifecycle:** **COMPLETE / 100% / FREEZE-STABILITY**  
**V1 P0/P1 remaining:** `0 / 0`  
**Post-V1 governance:** Issue `#432` is **CLOSED / COMPLETED**; its bounded server-side acceptance criteria are satisfied and this does **not** reopen V1.  
**Automatic next implementation milestone:** `NONE`  
**Authoritative closure:** [`docs/status/CRYSTAL_V1_CLOSURE_2026-08-22.md`](./status/CRYSTAL_V1_CLOSURE_2026-08-22.md)

This file describes implementation truth. Historical Reader/evaluation checkpoints remain retained evidence, but they no longer represent an unfinished V1 milestone. Resolve live GitHub before treating issue, PR, CI, governance or repository-head state as current.

**Historical technical checkpoint (post-#519):** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; [PR #519](./design/ISSUE_504_CONFIRMED_LINEAGE.md) merged; [Issue #504](https://github.com/velantrian/velantrim-exocortex-crystal/issues/504) closed at that checkpoint.
**Historical exact-main hosted CI:** [run 46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) — **9/9 SUCCESS**; this is retained hosted evidence, not the current main run or a new local test.
**Documentation reconciliation:** editorial review is `IN_PROGRESS`. This work covers documentation.

## Current publication checkpoint — 2026-11-30

**Current repository head:** `main@383926ec7981462e60bad62c8334f1d5a5ede4e0`; PR #520 is `MERGED`, with final PR head `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741`.
**Post-merge hosted CI:** [run 46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) — **9/9 SUCCESS**. This is hosted evidence, not a local run.

Publication is separate from editorial review: all ten language scopes remain `IN_PROGRESS`; native-speaker certification has not been performed; Arabic RTL/bidi visual review is `NOT TESTED`. The historical discrepancy `142 passed + 3 scenario failures` remains `UNRESOLVED` (scenario names/logs unavailable). No local runtime suite was run for this documentation-only task. See [Translation Status](./TRANSLATION_STATUS.md).

## Implemented V1 capability truth

Crystal V1 is a local-first evidence/memory kernel and bounded decision boundary. Implemented V1 responsibilities include evidence admission, provenance/lineage, bounded canonical writes, Guardian and fixed TruthGate boundaries, traces, sealed receipts/replay, local persistence/recovery and the bounded Reader components listed below.

| Capability | Status | Primary implementation |
|---|---|---|
| RC-1 source/session skeleton | **IMPLEMENTED** | `core/reader_core.py` |
| RC-2 structural map | **IMPLEMENTED** | `core/reader_structure.py` |
| RC-3 multi-pass mechanics | **IMPLEMENTED** | `core/reader_passes.py` |
| RC-4 proposition extraction contract/runtime | **IMPLEMENTED** | `core/reader_extraction.py` |
| RC-5 relation candidates | **IMPLEMENTED** | `core/reader_relations.py` |
| RC-6 bounded long-context strategy | **IMPLEMENTED** | `core/reader_long_context.py` |
| RC-7 explicit cross-document candidate links | **IMPLEMENTED** | `core/reader_cross_document.py` |
| Reader RC-9 lexical candidate discovery | **IMPLEMENTED** | `core/reader_lexical_discovery.py` |
| Reader Product Bridge v0.1 | **IMPLEMENTED / POST-V1 / NOT PRODUCTION-AUTHORIZED** | `core/reader_product_bridge.py` |
| Local file Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | `core/reader_file_source.py` |
| Local PDF Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | `core/reader_pdf_source.py` |
| Public current-evidence standing / exact resolved-claim binding | **IMPLEMENTED** | `core/query_pipeline.py`, `core/evidence.py` |
| Dedicated/full autonomous Reader | **NOT IMPLEMENTED** | `dedicated_reader_core=false` |
| Semantic/hybrid Reader runtime | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| Reader FTS / ANN / vector DB | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| NLI runtime filter / CrossEncoder reranker | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| RRTIC runtime provider | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| PostgreSQL/pgvector active runtime | **NOT AUTHORIZED / INACTIVE** | `active=false` |

```text
reader_core_rc1_skeleton               = true
reader_core_rc2_structural_map         = true
reader_core_rc3_multi_pass_mechanics   = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates    = true
reader_core_rc6_long_context_strategy  = true
reader_core_rc7_cross_document_links   = true
reader_rc9_lexical_candidate_discovery = true
bounded_reader_product_bridge_v0_1     = true
reader_file_source_v0_1                = true
reader_pdf_source_v0_1                 = true
dedicated_reader_core                  = false
```

## Current public evidence-standing boundary

PR #464 / Issue #463 hardened the public read-only answer path. A resolved `VERIFIED` fact may ground a factual public answer only while qualifying replayable evidence remains, and the evidence must bind to the exact TrustSnapshot-resolved claim being used for grounding.

```text
same fact_id != same claim
evidence(C1) != evidence(C2)
historical VERIFIED != current evidence-backed standing
support loss != falsity
receipt authenticity != current standing
```

This is a read-authority hardening only: no historical ESM or receipt rewrite, no Canon authority expansion, no TruthGate/Guardian/WriteGate weakening, and no production authorization.

## Immutable Reader provenance retained under V1 closure

The lifecycle overlay does not replace the historical Reader evidence chain:

- RC-7 merged baseline: `main@b5541ce504af9002c8d3e2dcfa44ef4c0ead86c1` / PR #372 / post-merge CI `31572918731`;
- RC-9 implementation baseline: `main@f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61` / PR #376 / post-merge CI `31594027040`;
- retained RC-10 architecture decision: #377;
- post-RC-10 reassessment: #382, which selected **Evaluation Surface v2** as an orchestration/evaluation-only path before later comparator work;
- signed RRTIC architecture checkpoint: `76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` / PR #392 / post-merge CI `31771677028`.

These identifiers are immutable provenance. They do not make any historical milestone current again and do not authorize a new runtime.

## Research/evaluation evidence is not implementation

The following completed milestones remain immutable evidence but do not authorize runtime expansion:

| Evidence / contract | Result | Runtime meaning |
|---|---|---|
| RC-8 retrieval decision | architecture/research complete | deterministic lexical baseline selected first |
| Reader Retrieval Evaluation Surface v2 | frozen judged surface | no runtime added |
| Comparator v1 | `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` | semantic comparator rejected as runtime authorization |
| NLI neutral-filter v1 | `NLI_NEUTRAL_FILTER_GATE_FAILED` | filter rejected as Reader retrieval stage |
| RRTIC-v1 | frozen typed inspection contract | no model/filter/reranker/provider added |

## RC-9 retained implementation evidence

Historical RC-9 K=5 evidence remains immutable provenance:

- Recall@5 `0.937500`;
- Precision@5 `0.187500`;
- MRR `0.895833`;
- paired hard-negative rate@5 `1.000000`;
- useful hits `15/16`;
- hard-negative hits `4/4`;
- classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

These are retrieval measurements, not semantic/adjudication accuracy. V1 closure does not reinterpret those results.

## Reader Retrieval Evaluation Surface v2 — retained frozen surface

Final frozen v2 surface: 24 queries, 12 primary strata ×2, 6 candidates/query, 144/144 explicit qrels, judgment coverage `1.0`, K=5, composite SHA-256 `753cc550bc5fc47697aa6d7b1cda294bf11abaa08d515816e5e1db59eb526cdd`.

Final unchanged RC-9 v2 control:

- useful hits **42 / 48**;
- Recall@5 **0.875000**;
- fixed-slot Precision@5 **0.350000**;
- judged precision-over-returned **0.355932**;
- MRR **0.857639**;
- hard-negative hits **38 / 48**;
- hard-negative rate@5 **0.791667**.

Classification: `LEXICAL_CONTROL_EXPOSES_MULTI_STRATUM_GAPS`.

## Authority firewall

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
working-set coverage != comprehension proof
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
retrieval match != evidence
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
ranking != epistemic authority
candidate discovery != candidate adjudication
comparison pass != runtime authorization
evaluation pass != runtime authorization
research != runtime
spec != implementation
receipt != truth
model output != Canon
CI green != production
```

TruthGate default remains deterministic and versioned:

```text
DEFAULT_MIN_CONFIDENCE = 0.05
TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"
```

Process-local adaptation may remain telemetry/research but does not change default admission authority.

## Persistence and recovery

SQLite remains the ordinary active local-first storage profile. V1 includes restart continuity, backup/verify/inactive restore, bounded logical export and explicit outbox recovery for post-gate merge failure.

```text
SQLite ordinary active local-first
→ backup / verify / inactive restore
→ bounded logical export
→ PostgreSQL 16 + pgvector inactive import/equivalence
→ active=false
```

PostgreSQL/pgvector activation, queue federation, distributed exactly-once behavior and distributed sync are outside V1 authority.

## Post-V1 memory lifecycle — bounded maintenance

At the merged code checkpoint `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, PR #519 closed Issue #504 with a bounded, content-free lineage and cascade-recovery contract. SQLite schema v7 stores `fact_lineage` (`derived_fact_id`, `source_fact_id`, `created_at`) and `erasure_cascade_targets` (`source_fact_id`, `dependent_fact_id`, `captured_at`). The production registration path is an authenticated curator supersede operation requiring explicit confirmation of exactly one source. Ordinary conflict `SUPERSEDE` does not establish causality; a previously independent fact cannot acquire lineage retroactively. A cascade uses durable L1 IDs and captured legacy L3-only targets; pending cascade intent is retained until descendant cleanup completes. Physical L3 projection remains a separate, retryable store operation, not a distributed transaction.

The fix is not complete lineage across every producer path, does not support multi-source lineage, and does not prove distributed atomicity/exactly-once or global deletion of backups, exports, remote/provider copies or independent stores. Recovery is not new admission; no automatic re-formation or re-ingestion of erased knowledge is implemented or authorized. Draft PR #518 remains a separate conflicting candidate with `erasure_cascade_targets(parent_id, derived_id)` rather than the merged `(source_fact_id, dependent_fact_id, captured_at)` schema; coordinate a reviewed schema migration before combining. The user-reported independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved because scenario names/logs were not supplied. This reconciliation did not rerun those scenarios or any runtime suite.

See [Current Status](./STATUS.md) and [Safety, Privacy and Failure Boundaries](./SAFETY_PRIVACY_AND_FAILURES.md).

## Validation / governance

The permanent V1 PR matrix consists of nine checks: `code-quality`, `Ring Zero mutation gate`, `docs-status`, `test (3.11)`, `test (3.12)`, `jsonl-integrity`, `eval-gate`, `security`, and `docker-build`.

PR #446 exercised the matrix successfully before being closed without merge. That remains historical V1 closure evidence.

Live ruleset read-back on 2026-09-07 confirms that `crystal-main-governance` / `20602128` is active on the default branch, requires review-thread resolution, and requires all nine permanent CI check contexts. Required approval count remains `0`; bypass actors are absent and the current user cannot bypass. Issue #432 is therefore **CLOSED / COMPLETED**. This governance closure does not reopen V1 and changes no runtime/epistemic authority.

## Localization / grant

Localization parity and historical provenance are owned by [`docs/TRANSLATION_STATUS.md`](./TRANSLATION_STATUS.md). The new post-#519 overlay records all nine locale packs as `IN_PROGRESS` for editorial review; inherited `CURRENT` markers remain checkpoint-scoped history. No native-speaker certification is implied.

NLnet remains **submitted / not selected / not awarded**. Approximate €50,000 remains planning context only.

## Future work boundary

No P0/P1 implementation work remains in the **V1 completion program**. Post-V1 governance #432 is closed/completed. P2/P3, research, deferred and frozen items are non-blocking backlog only.

V1 completion does **not** authorize:

- V1.x or V2;
- semantic/hybrid/vector Reader runtime;
- GraphRAG or advanced RAG runtime;
- PostgreSQL/pgvector activation;
- EPIS/EITI runtime integration;
- distributed sync or queue federation;
- central authority routing;
- automatic transfer of Titan research into Crystal.

Any future implementation phase requires a separate explicit owner decision, bounded scope and fresh validation design.

## Stop boundary

```text
CRYSTAL V1 = COMPLETE
DONE = 100%
REMAINING = 0%
V1 P0 = 0
V1 P1 = 0
POST-V1 GOVERNANCE #432 = CLOSED / COMPLETED
PHASE = FREEZE / STABILITY
AUTOMATIC NEXT MILESTONE = NONE
```
