<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->


## Overlay de estado post-#519 — IN_PROGRESS

**Fuente técnica actual:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 está merged y Issue #504 está cerrado en esa fuente. Esta reconciliación documental permanece `IN_PROGRESS` en un Draft PR separado; el reviewer check está pendiente, no se realizó native-speaker review y no se ejecutó render RTL de Arabic. Los marcadores `CURRENT` y hashes anteriores se conservan únicamente como provenance histórica de sus checkpoints.

El contrato vigente es SQLite schema v7 con `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, ambos content-free. La lineage solo se crea en la ruta autenticada de curator supersede cuando se confirma explícitamente exactamente un source; el conflicto ordinario `SUPERSEDE` no demuestra causalidad. La cobertura de producer paths no está demostrada y multi-source no está soportado. La continuación/recuperación bounded usa lineage durable L1 y los IDs capturados de targets legacy L3-only; recovery no es new admission. La proyección física L3 es separada y no es una distributed transaction.

No se afirma borrado global de backups, exports, copias remotas/provider o independent stores; tampoco distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance ni cobertura completa de producers. PR #518 sigue siendo un Draft separado y conflictivo con `erasure_cascade_targets(parent_id, derived_id)`; no debe combinarse sin reviewed migration/unification. La discrepancia histórica `142 passed + 3 scenario failures` sigue `UNRESOLVED` y no es un test nuevo. Exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) es evidencia existente 9/9 SUCCESS, no ejecución local.

Se preservan estas distinciones: `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: es -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Fronteras de seguridad, privacidad y fallos

**Fuente:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

Esta vista no sustituye pruebas, revisión de seguridad ni análisis jurídico.

## Seguridad epistémica

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian y TruthGate siguen siendo fronteras de admisión. Las consultas públicas son
read-only y el ingest explícito es la escritura separada. Crystal no garantiza verdad ni
cero alucinaciones; busca que lo no respaldado sea bloqueado, etiquetado, rechazado o auditable.

## Frontera local

La instalación predeterminada no exige cloud, LLM, telemetría ni analytics. SQLite es el
perfil activo ordinario. `auto` durable puede elegir LadybugDB opcional o SQLite y bloquea
la elección; Mock es estado explícito de desarrollo/prueba. PostgreSQL/pgvector es solo un
target inactivo del operador con `active=false`.

## Datos y expansión opcional

Pueden almacenarse claims, metadata, provenance, estado epistémico, grafo, restricciones,
registros de erasure/audit, receipts, outbox, bundles, backups y exports. Los datos salen
de la frontera local únicamente al activar Anthropic, Neo4j remoto, Wikidata, Redis,
migración PostgreSQL, API amplia o copias externas.

## Cifrado y secretos

`VELANTRIM_ENCRYPTION_KEY` protege campos L1 seleccionados, no automáticamente L3, backups,
exports, receipts, logs o temporales. Se requieren cifrado de host y gestión de claves según
la sensibilidad. Las credenciales no deben entrar en profiles, bundles, receipts, logs,
issues ni Notion.

## API, privacidad y borrado

El baseline API usa authentication y loopback. Exposición externa requiere TLS,
autenticación revisada, least privilege, limits, monitoring e incident handling. Access,
rectification, restriction, erasure y processing record son controles de ingeniería, no
certificación RGPD. Borrar el store activo no borra globalmente copias independientes.

## Respuestas seguras a fallos

| Clase | Comportamiento esperado |
|---|---|
| Claim no respaldado | block, label o bounded refusal |
| Mutación read-only | reject / sin cambio de estado |
| Conflicto de profile | fallo antes de cache backend |
| Falta dependencia | error explícito, sin Mock oculto |
| Fallo import | rollback, `active=false` |
| Evidence mismatch | verification failure |
| Manipulación Receipt/audit | fallo digest/hash |
| Migración sobredimensionada | fail closed por límites |
| Exposición de red | solo explícita y autenticada |
| Copia tras erasure | inventario y borrado separados |

## No afirmaciones

Crystal no es certificación de seguridad/legal/RGPD, prueba de escala arbitraria, runtime
PostgreSQL activo, sistema de migración automática, garantía de verdad perfecta, AGI,
consciencia ni evidencia de grant NLnet adjudicado.

Detalles: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md) y [resumen inglés](../SAFETY_PRIVACY_AND_FAILURES.md).

## Ciclo de vida bounded post-#519

En el checkpoint merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, PR #519 cerró Issue #504 con lineage content-free y recuperación de cascada. SQLite schema v7 conserva `fact_lineage(derived_fact_id, source_fact_id, created_at)` y `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Solo el authenticated curator supersede path con confirmación explícita de exactamente un source crea lineage; `SUPERSEDE` ordinario no prueba causalidad. La cobertura de producer paths y multi-source lineage no están demostradas.

Recovery no es new admission; L3 físico es una operación separada y no una transacción distribuida. No hay promesa de borrar backups, exports, copias remotas/provider o stores independientes, ni de distributed atomicity/exactly-once, GDPR/legal compliance, auto re-formation o automatic re-ingest. PR #518 sigue Draft separado con esquema incompatible `erasure_cascade_targets(parent_id, derived_id)`. La discrepancia histórica `142 passed + 3 scenario failures` permanece unresolved y no se rerun.
