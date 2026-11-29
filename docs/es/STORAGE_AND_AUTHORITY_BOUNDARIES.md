<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Overlay de estado post-#519 — IN_PROGRESS

**Fuente técnica actual:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. Esta reconciliación documental permanece `IN_PROGRESS` en un Draft PR separado; el reviewer check está pendiente, no se realizó native-speaker review y no se ejecutó render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/STORAGE_AND_AUTHORITY_BOUNDARIES.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/STORAGE_AND_AUTHORITY_BOUNDARIES.md@208f1c772ee3a112cb803d2413c120bef23adb05 -->
<!-- current-translation-source: docs/STORAGE_AND_AUTHORITY_BOUNDARIES.md@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb -->
<!-- d3-locale: es -->
<!-- d3-boundary: physical-l3-not-strict-canon -->
<!-- d3-boundary: public-query-read-only -->
<!-- d3-boundary: postgresql-active=false -->
<!-- d3-nonclaim: import-is-not-activation -->
<!-- d3-nonclaim: nlnet-not-awarded -->
<!-- d3-reader: rc1-skeleton-implemented -->
<!-- d3-reader: rc2-structural-map-implemented -->
<!-- d3-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d3-reader: rc4-proposition-extraction-implemented -->
<!-- d3-reader: rc5-relation-candidates-implemented -->
<!-- d3-nonclaim: dedicated-reader-core-not-implemented -->
# 🇪🇸 Límites de almacenamiento y autoridad

Crystal no equipara la presencia en storage con confianza y no permite que Retrieval/Inspection eludan Admission.

## Surface identities

```text
storage profile        = deployment identity
physical L3            = multi-status graph state
strict Canon           = trusted read projection
migration bundle       = operation evidence
retrieval score        = ranking signal
Reader artifact        = source-linked candidate
RC-9 retrieval result  = PRE-ADMISSION inspection candidate
RRTIC diagnostic       = typed inspection metadata
```

`core.query_pipeline.query()` es el read-only public query path. `HTTP /ask`, `CLI ask` y `MCP search` no realizan Reader-Admission writes.

## Compatibilidad Reader preservada

```text
RC-1 source/session
RC-2 structure
RC-3 pass ledger
RC-4 proposition
RC-5 relation candidate
RC-6 working set / SUMMARY
RC-7 cross-document candidate
RC-9 lexical candidate discovery
```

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

RC-9 aporta únicamente deterministic lexical ranking y provenance metadata. RRTIC-v1 añade únicamente vocabulario architecture-level typed suspicion / qualifier.

```text
retrieval match != evidence
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC diagnostic != RC-5 registered relation
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
```

## Memory / Authority

| Superficie | Rol | Frontera |
|---|---|---|
| L0 | working cache | ephemeral |
| L1 | SQLite operational state | durable operational memory |
| L2 | pending/review | candidate state |
| physical L3 | multi-status graph | not strict Canon |
| Guardian | structural/safety | admission boundary |
| TruthGate | admission policy | not objective oracle |
| TrustSnapshot | reconciliation | deny-dominant |
| CanonicalView | read projection | trusted grounding surface |

## SQLite / PostgreSQL

```text
SQLite active local-first
→ backup / independent verification / inactive restore
→ bounded logical export
→ PostgreSQL 16 + pgvector inactive import
→ independent exact equivalence
→ active=false
```

Import/Equivalence es operation evidence, **no Activation**, no automatic switching, cutover, rollback, dual-write, Reader vector runtime ni admission authority.

## Isolation rules

Las Reader/retrieval/evaluation layers no pueden modificar un Truth Status porque un candidate esté bien ranked; convertir un NLI label en proposition identity; elegir un contradiction winner; admitir Evidence; eludir Guardian/TruthGate; ni escribir directamente strict Canon.

Comparator v1 y NLI neutral-filter v1 siguen siendo frozen failed evaluation evidence. `dedicated_reader_core=false`; `semantic_hybrid_reader_runtime=false`; `rrtic_runtime_authorization=false`; `nli_reader_runtime_filter=false`.

## Privacy / Non-claims

El source restriction/sensitivity context sigue siendo policy metadata; rank, working-set filling o RRTIC qualifier no debilitan Privacy. No se reivindican active PostgreSQL Reader runtime, automatic switching, semantic/hybrid Reader runtime, FTS/ANN/vector DB, RRTIC runtime provider, automatic evidence/identity/Canon authority, security/legal/GDPR certification ni awarded funding.

NLnet sigue **submitted / not selected / not awarded**; aproximadamente €50,000 es planning only.

Historical Spanish source: `main@208f1c772ee3a112cb803d2413c120bef23adb05`. Current Spanish refresh audit source: `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`.


## Schema v7 y límites de erasure

SQLite schema v7 mantiene lineage y targets content-free: `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. La lineage se crea solo en el authenticated curator supersede path con confirmación explícita de exactamente un source. Un conflicto ordinario `SUPERSEDE` no prueba causalidad; lineage no equivale a admission.

Recovery puede reanudar una cascada, pero recovery no es new admission y la proyección física L3 permanece separada/retryable. No se garantiza borrado global de backups, exports, copias remotas/provider o stores independientes, ni distributed atomicity/exactly-once, GDPR/legal compliance, auto re-formation o automatic re-ingest. PR #518 permanece Draft separado con `erasure_cascade_targets(parent_id, derived_id)`, esquema incompatible que requiere revisión propia.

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
