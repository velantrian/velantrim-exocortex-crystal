<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Overlay de estado post-#519 — IN_PROGRESS

**Fuente técnica actual:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. Esta reconciliación documental permanece `IN_PROGRESS` en un Draft PR separado; el reviewer check está pendiente, no se realizó native-speaker review y no se ejecutó render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/STATUS.md@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb -->
<!-- truthgate-v1-source: docs/STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: es -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# 🇪🇸 Crystal — estado actual

**Fecha de estado:** 2026-08-15  
**Architecture checkpoint congelado:** `76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` — Reader Retrieval Typed Inspection Contract v1 / PR #392  
**RRTIC exact-head CI:** `31754798549` — 9/9 SUCCESS  
**RRTIC post-merge CI:** `31771677028` — 9/9 SUCCESS  
**Spanish parity audit base:** `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`.

## TruthGate v1 — revisión posterior a PR #440

Esta página D1 se volvió a revisar contra el cambio material de la política inglesa en `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a`. La política TruthGate predeterminada para `WORLD_FACT` ahora es fija y versionada: `DEFAULT_MIN_CONFIDENCE = 0.05`, `TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`. La adaptación local al proceso sigue siendo telemetría/investigación y no cambia silenciosamente la autoridad de admission predeterminada. Esta aclaración no activa Reader/RAG/retrieval runtime ni PostgreSQL/pgvector, no amplía Canon y no transfiere autoridad a Titan. Los source markers anteriores se conservan como provenance histórica.

> 📎 Las siguientes cifras de runtime son retained historical compatibility evidence, no el recuento actual de tests del repositorio.

```text
bbd816c09dd39a02e6de6c1014438490572f40f6
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
```

## Current Reader position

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
rrtic_runtime_authorization = false
nli_reader_runtime_filter = false
```

RC-1…RC-7 son bounded Reader layers implementadas. RC-8 es una decisión architecture/research completada. RC-9 es deterministic lexical PRE-ADMISSION discovery implementado. Comparator v1 y NLI neutral-filter v1 son evaluaciones congeladas con failed gates. RRTIC-v1 es un typed-inspection architecture contract congelado sin runtime provider.

## Evidence chain

```text
RC-9 lexical discovery
        ↓
Evaluation Surface v2
        ↓
Comparator v1
recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
post-NLI reassessment
relation-contract mismatch
        ↓
RRTIC-v1
architecture contract only
```

Control RC-9 K=5 conservado: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard-negative hits `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Comparator-v1 classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`. NLI-v1 classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`.

## RRTIC-v1

RRTIC-v1 define las suspicion-only relation families `EQUIVALENCE_SUSPECT`, `RELATED_SUSPECT`, `CONTRADICTION_SUSPECT`, `QUALIFICATION_SUSPECT`, `TOPIC_ONLY_SUSPECT`, `UNKNOWN` y los qualifier states `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE`.

El contrato no ejecuta model execution, filtering, reranking, identity decision, evidence admission, contradiction adjudication ni Canon mutation.

## Authority boundaries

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
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
```

Guardian, TruthGate, TrustSnapshot y CanonicalView siguen siendo Authority/read surfaces distintas. Public `HTTP /ask`, `CLI ask` y `MCP search` siguen read-only.

## Storage / grant / localization

SQLite sigue ordinary active local-first. PostgreSQL/pgvector sigue inactivo `active=false`; no existe automatic backend switching.

NLnet sigue **submitted / not selected / not awarded**; aproximadamente €50,000 es planning only; budget change none.

La Spanish current parity se audita contra `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`. El antiguo source marker `a497b7d3cfbe59ca75b11d7449d5a728455b3130` permanece como provenance histórica. El lifecycle state actual del repositorio siempre debe resolverse desde GitHub live.


## Reconciliación técnica post-#519

El checkpoint actual de código es `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 CLOSED. El alcance merged es bounded: SQLite schema v7 añade lineage content-free en `fact_lineage(derived_fact_id, source_fact_id, created_at)` y snapshots content-free en `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Solo el authenticated curator supersede path con confirmación explícita de un único source establece lineage; `SUPERSEDE` ordinario no establece causalidad. No se ha probado cobertura de todos los producer paths ni multi-source lineage.

Recovery puede reanudar una cascada con IDs L1 y targets legacy L3-only capturados, pero recovery no es new admission. L3 físico sigue separado y no es distributed atomicity. No se afirma borrado global de copias, GDPR/legal compliance, exactly-once, auto re-formation ni automatic re-ingest. PR #518 permanece Draft separado e incompatible (`erasure_cascade_targets(parent_id, derived_id)`). La evidencia histórica `142 passed + 3 scenario failures` permanece `UNRESOLVED`, sin nombres/logs y sin rerun. CI hosted main 46235582855 es 9/9 SUCCESS existente, no ejecución local.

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
