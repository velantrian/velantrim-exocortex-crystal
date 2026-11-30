<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Estado de publicación actual — 2026-11-30

`main@383926ec7981462e60bad62c8334f1d5a5ede4e0` incluye PR #520 (`MERGED`; HEAD final `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741`). El CI hosted post-merge [46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) completó 9/9 `SUCCESS`.

La publicación no equivale a certificación editorial: los diez ámbitos de idioma siguen `IN_PROGRESS`; no se realizó native-speaker certification; la revisión visual RTL/bidi de Arabic es `NOT TESTED`. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED`. No se ejecutó el runtime suite local en esta tarea documental.

## Registro histórico post-#519 — checkpoint 2026-11-29

**Fuente técnica del checkpoint histórico:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. El checkpoint conserva la reconciliación documental `IN_PROGRESS`; la revisión editorial sigue pendiente y no equivale a native-speaker review ni a render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/IMPLEMENTATION_STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/IMPLEMENTATION_STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/IMPLEMENTATION_STATUS.md@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb -->
<!-- truthgate-v1-source: docs/IMPLEMENTATION_STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: es -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# 🇪🇸 Crystal — estado de implementación

**Architecture checkpoint congelado:** `main@76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` / PR #392; post-merge CI `31771677028` — 9/9 SUCCESS.  
**Signed RC-9 implementation baseline:** `main@f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61` / PR #376; post-merge CI `31594027040`.  
**Última model-backed evaluation completada:** NLI neutral-filter v1 / PR #389 — frozen gate FAIL.  
**Architecture contract actual congelado:** RRTIC-v1 / Issue #391 / PR #392 — sin runtime authorization.  
**Spanish parity audit base:** `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`.

## TruthGate v1 — reconciliación de implementación después de PR #440

Esta página D1 se volvió a revisar contra el cambio material de la política inglesa en `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a`. La admission predeterminada de `WORLD_FACT` usa una política fija y versionada: `DEFAULT_MIN_CONFIDENCE = 0.05`, `TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`. La adaptación local al proceso sigue siendo telemetría/investigación y no cambia el threshold de admission predeterminado. El `min_confidence` explícito sigue siendo un parámetro bounded del caller para flujos internos/tests existentes. Esto no añade Reader/RAG/retrieval runtime, no activa PostgreSQL/pgvector, no amplía Canon y no transfiere autoridad a Titan. Los source markers anteriores se conservan como provenance histórica.

## Reader capabilities realmente implementadas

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
semantic_hybrid_reader_runtime         = false
rrtic_runtime_authorization            = false
nli_reader_runtime_filter              = false
```

| Capability | Estado | Implementación / significado |
|---|---|---|
| RC-1 source/session skeleton | **IMPLEMENTED** | `core/reader_core.py` |
| RC-2 structural map | **IMPLEMENTED** | `core/reader_structure.py` |
| RC-3 multi-pass mechanics | **IMPLEMENTED** | `core/reader_passes.py` |
| RC-4 proposition extraction | **IMPLEMENTED** | `core/reader_extraction.py` |
| RC-5 relation candidates | **IMPLEMENTED** | `core/reader_relations.py` |
| RC-6 bounded long-context strategy | **IMPLEMENTED** | `core/reader_long_context.py` |
| RC-7 explicit cross-document candidate links | **IMPLEMENTED** | `core/reader_cross_document.py` |
| RC-9 lexical candidate discovery | **IMPLEMENTED** | `core/reader_lexical_discovery.py` |
| Reader Product Bridge v0.1 | **IMPLEMENTED / POST-V1 / NOT PRODUCTION-AUTHORIZED** | `core/reader_product_bridge.py` |
| Local file Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | `core/reader_file_source.py` |
| Local PDF Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | `core/reader_pdf_source.py` |
| Public current-evidence standing / exact resolved-claim binding | **IMPLEMENTED** | `core/query_pipeline.py`, `core/evidence.py` |
| Dedicated/full autonomous Reader | **NOT IMPLEMENTED** | `dedicated_reader_core=false` |
| Semantic/hybrid Reader runtime | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| Reader FTS / ANN / vector DB | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| NLI runtime filter / CrossEncoder reranker | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| RRTIC runtime provider | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |

## Research / Evaluation Evidence — no runtime implementation

| Evidence / Contract | Resultado | Significado runtime |
|---|---|---|
| RC-8 retrieval decision | architecture/research complete | deterministic lexical baseline selected first |
| Evaluation Surface v2 | frozen judged surface | no runtime added |
| Comparator v1 | `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` | semantic comparator rejected as runtime authorization |
| NLI neutral-filter v1 | `NLI_NEUTRAL_FILTER_GATE_FAILED` | filter rejected as Reader retrieval stage |
| RRTIC-v1 | frozen typed inspection architecture contract | no model/filter/reranker/provider added |

## RC-9 retained evidence

- Recall@5 `0.937500`;
- Precision@5 `0.187500`;
- MRR `0.895833`;
- paired hard-negative rate@5 `1.000000`;
- useful hits `15/16`;
- hard-negative hits `4/4`;
- classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Son medidas de retrieval, no semantic/adjudication accuracy.

## Evaluation Surface v2

Frozen surface: 24 queries, 12 primary strata ×2, 6 candidates/query, 144/144 explicit qrels, judgment coverage `1.0`, K=5, SHA-256 `753cc550bc5fc47697aa6d7b1cda294bf11abaa08d515816e5e1db59eb526cdd`.

RC-9 v2 control: useful hits **42 / 48**, Recall@5 **0.875000**, fixed-slot Precision@5 **0.350000**, judged precision-over-returned **0.355932**, MRR **0.857639**, hard-negative hits **38 / 48**, hard-negative rate@5 **0.791667**.

## Comparator v1

Comparator v1 alcanzó `48/48` useful v2 candidates con Recall@5 `1.0` y MRR `1.0`, pero recuperó `41/48` hard negatives. El historical RC-10 screen recuperó `4/4` hard negatives.

Classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`. No se autorizó semantic/hybrid Reader runtime.

## NLI neutral-filter v1

El filtro preregistered redujo los v2 hard-negative hits a `18/48`, pero los useful hits a `46/48`; historical useful hits a `15/16`. No-recall-loss overlay y frozen gates FAIL.

Classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`.

## RRTIC-v1 Contract

RRTIC-v1 responde al **relation-contract mismatch** post-NLI. Congela seis suspicion-only relation families y diez structural qualifier dimensions para que un futuro discriminator se evalúe contra un contrato explícito de relaciones/qualifiers y no contra un simple scalar similarity score.

```text
EQUIVALENCE_SUSPECT
RELATED_SUSPECT
CONTRADICTION_SUSPECT
QUALIFICATION_SUSPECT
TOPIC_ONLY_SUSPECT
UNKNOWN

MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE
```

RRTIC-v1 no es filter, reranker, model execution, identity engine, evidence admission, contradiction adjudication ni Canon mutation; tampoco registra automáticamente RC-5 relations.

## Retained Authority Firewall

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
similarity != identity
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
ranking != epistemic authority
candidate discovery != candidate adjudication
evaluation pass != runtime authorization
```

PostgreSQL/pgvector sigue `active=false`. SQLite sigue ordinary active local-first.

## Localization / Grant

La documentación española D1/D3/D4/D5 se actualiza en Issue #417 contra `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`. Los historical source markers siguen siendo provenance. Los cinco locale packs restantes refresh-needed no se actualizan en este milestone.

NLnet sigue **submitted / not selected / not awarded**. Aproximadamente €50,000 es planning only.

## Stop Boundary

La localization parity no crea ninguna capability nueva ni autoriza ningún nuevo model/discriminator/runtime milestone.


## Alcance implementado post-#519

PR #519 está merged en `main@b663aa8eeb78569337b2353f0462fe230ea913cf` e Issue #504 está cerrado. SQLite schema v7 implementa lineage content-free y targets de cascada content-free: `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. La registration de producción exige authenticated curator supersede y confirmación explícita de exactamente una fuente; `SUPERSEDE` ordinario no crea prueba causal. La cobertura de producer paths no es completa y multi-source lineage no está soportada.

La recuperación utiliza IDs L1 durables y targets legacy L3-only capturados; no es una nueva admission. La proyección física L3 es separada/retryable, no una transacción distribuida. No se implementa ni autoriza global copy deletion, distributed atomicity/exactly-once, auto re-formation o automatic re-ingest. PR #518 es Draft separado con el esquema incompatible `erasure_cascade_targets(parent_id, derived_id)` y requiere coordinación propia. La discrepancia histórica `142 passed + 3 scenario failures` sigue unresolved y no fue rerun; el run hosted main 46235582855 es 9/9 SUCCESS existente.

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
