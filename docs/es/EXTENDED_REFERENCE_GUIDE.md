<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Overlay de estado post-#519 — IN_PROGRESS

**Fuente técnica actual:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. Esta reconciliación documental permanece `IN_PROGRESS` en un Draft PR separado; el reviewer check está pendiente, no se realizó native-speaker review y no se ejecutó render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/EXTENDED_REFERENCE_POLICY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/EXTENDED_REFERENCE_POLICY.md@d5f7f1c4c0908d24f8994e4fbec45c102b9ab7d9 -->
<!-- current-translation-source: docs/EXTENDED_REFERENCE_POLICY.md@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb -->
<!-- d5-locale: es -->
<!-- d5-boundary: physical-l3-not-strict-canon -->
<!-- d5-boundary: retrieval-score-not-evidence -->
<!-- d5-boundary: model-output-not-source-truth -->
<!-- d5-boundary: migration-proof-not-claim-proof -->
<!-- d5-nonclaim: import-is-not-activation -->
<!-- d5-nonclaim: nlnet-not-awarded -->
<!-- d5-nonclaim: security-legal-gdpr-not-certified -->
<!-- d5-nonclaim: native-speaker-editorial-not-certified -->
<!-- d5-reader: rc1-skeleton-implemented -->
<!-- d5-reader: rc2-structural-map-implemented -->
<!-- d5-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d5-reader: rc4-proposition-extraction-implemented -->
<!-- d5-reader: rc5-relation-candidates-implemented -->
<!-- d5-nonclaim: dedicated-reader-core-not-implemented -->
# 🇪🇸 Extended Reference Guide — Crystal

Esta superficie reviewer/reference sitúa provenance y Authority explícita por encima de una narración práctica: una nueva Reader/retrieval/evaluation capability nunca recibe automáticamente autoridad epistémica.

## Core boundary

```text
physical L3 != strict Canon
retrieval score != evidence
model output != source truth
migration proof != claim proof
import != activation
ranking != epistemic authority
evaluation pass != runtime authorization
```

SQLite sigue ordinary active local-first; PostgreSQL/pgvector sigue inactivo `active=false`.

## Reader lineage

```text
RC-1 source/session
RC-2 caller-supplied structure
RC-3 explicit passes
RC-4 EXTRACTED_PROPOSITION
RC-5 relation candidates
RC-6 working sets + SUMMARY
RC-7 cross-document link candidates
RC-8 architecture/research decision
RC-9 lexical PRE-ADMISSION discovery
```

El vocabulario RC-5 sigue explícito:

```text
POSSIBLE_CONTRADICTION
EXCEPTION
QUALIFICATION
TENSION
```

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
reader_core_rc6_long_context_strategy = true
reader_core_rc7_cross_document_links = true
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core = false
semantic_hybrid_reader_runtime = false
nli_reader_runtime_filter = false
```

## Retained provenance / authority contract

```text
coverage != comprehension proof
pass completion != comprehension proof
working-set coverage != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

RC-7 exige diferentes document identities, current RC-4 candidates y exact two-sided source/session/pass/node/locator provenance. Inspection basis sigue siendo descriptivo y no es numeric Truth/Identity score.

## RC-9 Retrieval Evidence

RC-9 es una deterministic offline in-memory BM25 baseline. Control K=5 conservado: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard negatives `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Evaluation Surface v2 muestra multi-stratum lexical gaps. Estos benchmark results son Retrieval Evidence, no Truth/Evidence/Identity accuracy.

## Comparator / NLI

Comparator v1 restauró semantic recall pero falló proposition-level hard-negative discrimination: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`.

NLI neutral-filter v1 redujo hard-negative leakage pero perdió useful recall: `NLI_NEUTRAL_FILTER_GATE_FAILED`.

```text
NLI label != proposition identity
NLI contradiction != contradiction adjudication
filtering != epistemic authority
```

Ambos siguen siendo frozen Evaluation Evidence y no runtime components.

## RRTIC-v1

El post-NLI reassessment clasificó la capability ausente como relation-contract mismatch. RRTIC-v1 congela suspicion-only relation families y structural qualifier dimensions con states `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE`.

```text
RRTIC suspicion != adjudicated relation
RRTIC diagnostic != RC-5 registered relation
qualifier mismatch != truth decision
rrtic_runtime_authorization = false
```

RRTIC-v1 no ejecuta model execution, filtering, reranking, identity decision, evidence admission, contradiction adjudication ni Canon mutation.

## Authority path

```text
Reader / RC-9 / RRTIC inspection
→ explicit evidence/review process if separately initiated
→ Guardian
→ TruthGate
→ physical L3 / TrustSnapshot
→ CanonicalView / strict Canon projection
```

```text
retrieval match != evidence
similarity != identity
candidate discovery != candidate adjudication
```

## Grant / Non-claims / Localization

NLnet sigue **submitted / not selected / not awarded**. Aproximadamente **€50,000** es planning only; **budget change: none**.

No se reivindican security/legal/GDPR certification, native-speaker editorial certification, AGI/consciousness, universal truth, active PostgreSQL runtime, semantic/hybrid/vector Reader runtime, completed dedicated/full Reader ni automatic identity/corroboration/adjudication/evidence admission.

**Hito histórico (fecha del checkpoint: 2026-08-15; no es el estado actual de traducción):** Después de este Spanish milestone, cinco Reader-dependent locale packs permanecen `REFRESH_NEEDED`; German, French, Spanish y Russian son los current localized detail packs. Este documento no modifica ningún otro idioma.

El [Translation Status Ledger](../TRANSLATION_STATUS.md) contiene el estado general vigente; las cifras del hito anterior se conservan como provenance histórica.

Historical Spanish D5 source: `d5f7f1c4c0908d24f8994e4fbec45c102b9ab7d9`. Current Spanish refresh audit source: `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`.

Routes: [Policy](../EXTENDED_REFERENCE_POLICY.md), [Map](../DOCUMENTATION_MAP.md), [Status](../STATUS.md), [Architecture](../ARCHITECTURE.md), [ADR](../ADR.md), [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md), [Archive](../archive/README.md).


## Contrato de lineage y erasure confirmado

En `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, PR #519 está merged e Issue #504 cerrado. SQLite schema v7 usa `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage surge solo por confirmación explícita de exactamente una fuente en el authenticated curator supersede path; `SUPERSEDE` ordinario no prueba causalidad.

La cascade recovery es bounded y no es new admission. No se prueba lineage completa entre producer paths ni multi-source lineage. L3 físico sigue una operación separada y no una transacción distribuida. No se afirma borrado global de backups, exports, copias remotas/provider o stores independientes, GDPR/legal compliance, distributed atomicity/exactly-once, auto re-formation o automatic re-ingest. PR #518 sigue Draft separado con `erasure_cascade_targets(parent_id, derived_id)`, incompatible y pendiente de revisión de schema.

La discrepancia histórica `142 passed + 3 scenario failures` permanece `UNRESOLVED`; nombres/logs desconocidos y sin rerun. CI hosted main 46235582855 fue 9/9 SUCCESS como evidencia existente, no como ejecución de esta reconciliación.

### NLnet grant-only update

> Grant-only update; the full translation checkpoint remains historical and is not being declared newly current.

```text
proposal: submitted
submitted: true
under_review: false
awarded: false
status: submitted / not selected / not awarded
review: completed
decision: NOT_SELECTED
award status: NOT_AWARDED
decision date: 2026-10-09
```
