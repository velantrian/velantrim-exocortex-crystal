<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Overlay de estado post-#519 — IN_PROGRESS

**Fuente técnica actual:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. Esta reconciliación documental permanece `IN_PROGRESS` en un Draft PR separado; el reviewer check está pendiente, no se realizó native-speaker review y no se ejecutó render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d1-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d1-status: CURRENT -->
<!-- d2-source: main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- d2-status: CURRENT -->
<!-- d3-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d3-status: CURRENT -->
<!-- d4-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d4-status: CURRENT -->
<!-- d5-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d5-status: CURRENT -->
<!-- current-spanish-parity-source: main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb -->
<!-- current-english-readme-source: main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883 -->
# 🇪🇸 Documentación de Crystal en español

El paquete público/localizado español se ha actualizado desde su presentación histórica RC-1/RC-2 hasta la verdad arquitectónica pública **post-RC-9 / post-NLI / RRTIC-v1**. El inglés sigue siendo la primary source y el conflict resolver; la machine/evidence truth se resuelve desde GitHub live, `docs/ai/**`, el implementation manifest, los tests ejecutables y el exact CI.

## 🧭 Routing

```text
👤 Human
README.es.md
   ↓
docs/es/README.md
   ↓
ARCHITECTURE_OVERVIEW.md
   ↓
STATUS.md + IMPLEMENTATION_STATUS.md

🤖 AI / automated auditor
docs/ai/README.md
   ↓
AGENTS.md
   ↓
docs/status/implementation-manifest.json
   ↓
English authoritative contracts / tests / exact CI
```

## 📊 Current Reader truth

```text
RC-1…RC-7            = implemented bounded layers
RC-8                  = completed architecture/research decision
RC-9                  = implemented lexical PRE-ADMISSION discovery
Comparator v1         = frozen evaluation / gate FAIL
NLI neutral-filter v1 = frozen evaluation / gate FAIL
RRTIC-v1              = frozen architecture contract only
semantic runtime      = not authorized
dedicated Reader      = not implemented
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
rrtic_runtime_authorization = false
nli_reader_runtime_filter = false
```

## 📚 Superficies españolas

| Grupo | Documento | Estado |
|---|---|---|
| Root | [README.es.md](../../README.es.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Quick Start](./QUICKSTART.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Status](./STATUS.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Implementation Status](./IMPLEMENTATION_STATUS.md) | IN_PROGRESS; reviewer check pending |
| D2 | [Reviewer Guide](./REVIEWER_GUIDE.md) | IN_PROGRESS; reviewer check pending |
| D2 | [Safety/Privacy/Failures](./SAFETY_PRIVACY_AND_FAILURES.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Architecture Overview](./ARCHITECTURE_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Storage/Authority](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Grant Overview](./GRANT_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Glossary](./GLOSSARY.md) | IN_PROGRESS; reviewer check pending |
| D5 | [Extended Reference Guide](./EXTENDED_REFERENCE_GUIDE.md) | IN_PROGRESS; reviewer check pending |

## 🛡 Authority Firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

Las fronteras históricas cross-document permanecen preservadas:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite sigue ordinary active local-first. PostgreSQL/pgvector Reader sigue inactivo: `active=false`. NLnet sigue **submitted / not selected / not awarded**; aproximadamente €50,000 es planning only.

## 📎 Provenance de localización

El checkpoint raíz español histórico `main@6b45bdd196eb42dea7bc30f58d69799b4b1712f2` sigue siendo provenance. El phased source checkpoint `main@51c205fe048fd69d39fcd47b43e042a50de432bc` continúa formando parte del contrato ejecutable D1/D3/D4/D5. Ninguno de esos anchors significa que el paquete español actual siga en ese antiguo estado arquitectónico.

Spanish parity refresh audit source: `main@bbe6b0d3d90d80b3c669ddab5fc56aa1bfe419eb`. Human-first English README source: `main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883`.

El overlay post-#519 mantiene este paquete `IN_PROGRESS`; los antiguos recuentos de `REFRESH_NEEDED` son provenance histórica y no estado actual.

## 🌍 Navegación de localización

- [Localization policy](../LOCALIZATION_POLICY.md)
- [Translation status](../TRANSLATION_STATUS.md)

Estos documentos definen la semántica de los source checkpoints y evitan interpretar automáticamente un `CURRENT` antiguo como paridad con una fuente inglesa posterior.


## 🧩 Reconciliación técnica post-#519

El main verificado `b663aa8eeb78569337b2353f0462fe230ea913cf` incorpora PR #519 merged e Issue #504 CLOSED. El contrato de memoria usa SQLite schema v7: `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` son content-free. Solo la ruta autenticada de curator supersede registra lineage tras confirmar exactamente una fuente; `SUPERSEDE` ordinario no demuestra causalidad. La cobertura completa de producer paths y multi-source lineage siguen sin probarse; recovery no es new admission.

PR #518 continúa siendo Draft separado con `erasure_cascade_targets(parent_id, derived_id)`, incompatible con el esquema merged; no se combina ni se cierra aquí. La discrepancia histórica `142 passed + 3 scenario failures` sigue sin resolver y no se interpreta como ejecución nueva. El CI hosted de main 46235582855 aporta 9/9 SUCCESS como evidencia existente, no como test local.

Las superficies españolas se sincronizan contra este main en un Draft documental aún no merged. No hubo revisión human/native-speaker ni comprobación de renderizado Arabic RTL.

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
