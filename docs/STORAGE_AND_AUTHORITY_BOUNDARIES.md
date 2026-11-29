<!-- d3-source-contract: CURRENT -->
<!-- d3-source-scope: architecture-storage-authority -->
# Storage and Authority Boundaries

**Historical status record date:** 2026-08-12\
**Runtime checkpoint:** `bbd816c09dd39a02e6de6c1014438490572f40f6`.

## 1. Separate identities

```text
storage profile        = deployment identity
physical L3            = multi-status graph state
strict Canon           = trusted read projection
migration bundle       = operation evidence
retrieval score        = ranking signal
model output           = generated text
Reader artifact        = source-linked observation/candidate
Reader structure       = version-bound document metadata
Reader pass ledger     = reading-process audit state
Reader proposition     = pre-admission RC-4 candidate
Reader relation        = pre-admission RC-5 candidate relation
Reader working set     = bounded RC-6 context snapshot over direct RC-4 leaves
Reader SUMMARY         = caller-supplied RC-6 synthesis candidate with direct leaf provenance
```

None automatically implies another. Reader state cannot bypass Guardian or TruthGate.

## 2. Physical L3 vs strict Canon

Physical L3 may contain multiple epistemic statuses. Strict Canon is a deny-dominant trusted read projection.

```text
stored in L3            != trusted answer material
retrieved               != admitted
high score              != evidence
frequent copy           != independent corroboration
Reader card             != admitted fact
Reader structure        != truth/confidence
Reader pass complete    != comprehension or truth
working-set coverage    != comprehension proof
EXTRACTED_PROPOSITION   != verified fact
Reader candidate        != admitted evidence
relation candidate      != admitted evidence
contradiction candidate != confirmed contradiction
summary                 != source text
summary                 != evidence
summary                 != verified fact
summary                 != Canon admission
```

## 3. Read/write separation

Public `HTTP /ask`, `CLI ask` and `MCP search` use the read-only query pipeline. Explicit ingest is admission-capable through Guardian/TruthGate. Reader RC-1 through RC-6 are upstream domain layers and do not perform admission.

For public factual answer grounding, a `VERIFIED` fact must retain qualifying replayable evidence bound to the exact `TrustSnapshot`-resolved claim (#464). A matching fact ID, historical verdict or sealed receipt is not enough; loss of current support does not prove falsity. This is a read-authority condition, not a new admission or a rewrite of historical decisions.

## 4. SQLite lifecycle and PostgreSQL target

```text
active SQLite store
→ backup / independent verification / inactive restore
→ bounded logical export
→ optional PostgreSQL 16 + pgvector inactive import
→ independent exact-state equivalence
→ active=false
```

PostgreSQL is absent from ordinary runtime composition. RC-5 introduces no schema migration and no backend selection/switching. RC-6 also adds no Reader durable schema, migration, activation or backend selection/switching.

## 5. Reader source/version boundary

RC-1 binds every Reader artifact to an exact `SourceVersion`. RC-2 structure, RC-3 passes, RC-4 propositions, RC-5 relations and RC-6 working sets/summaries remain inside that source/version authority boundary.

RC-4 candidate registration requires completed substantive RC-3 context. RC-5 accepts only candidates actually registered in one RC-4 extractor, requires the same session and exact source version, and preserves both sides' primary/supporting `SourceLocator` provenance plus candidate IDs.

`ReaderRelationRegistry` fails closed for stale/finished Reader sessions, unknown candidates, duplicate relation IDs, duplicate symmetric semantic pairs, mismatched source versions, inconsistent candidate session identity and detached candidate cards.

`POSSIBLE_CONTRADICTION` and `TENSION` are candidate suspicions, not contradiction dispositions. `EXCEPTION` and `QUALIFICATION` remain separate directional relations.

RC-6 accepts the registered candidate set of one existing RC-4 extractor only. Before planning it re-validates candidate session/source, `EXTRACTED_PROPOSITION` fidelity, SegmentCard registration, completed pass state, recovered RC-2 structure and current `PROCESSED`/`REVISITED` coverage/provenance. Candidates are ordered by RC-2 structural order with candidate-ID tie-break and greedily packed into working sets under explicit candidate-count and unique source-locator budgets. Candidate provenance is atomic: if a candidate alone cannot fit the declared locator budget, planning fails closed.

An optional RC-5 registry may contribute existing relation IDs to a working set only when both relation sides are already inside that set. RC-6 does not infer a cross-set relation.

A caller may explicitly register a `SourceFidelity.SUMMARY` for one current working set. Before registration RC-6 rechecks the working-set direct-leaf provenance snapshot against the current RC-4 candidates, then records the exact RC-4 candidate IDs and direct replayable source locators. Summary text is not generated automatically and another summary cannot serve as the only provenance source.

Reader Product Bridge v0.1 and the local UTF-8 text/Markdown and PDF source bridges v0.1 are implemented bounded post-V1 read-side components (#455, #457, #458). They prepare or execute caller-supplied bounded Reader inspection before admission; they do not authorize semantic/model execution, evidence admission, Canon writes, or production use.

## 6. Authority isolation

RC-5 does not call `core.evidence.attach_evidence()`, create `evidence_spans`, write strict Canon, mutate `truth_status` or ESM, weaken Guardian/TruthGate, promote confidence, assert evidence sufficiency or choose a contradiction winner. It does not import the existing contradiction-resolution modules.

RC-6 preserves the same authority firewall. It imports only Reader layers, exposes count/resource telemetry only, and carries no truth/confidence/evidence-sufficiency/resolution/winner fields. It does not admit evidence, resolve contradictions, promote confidence, mutate truth/ESM/Canon or gain planner/belief-update authority.

No raw-source semantic comparison, semantic similarity proof, automatic equivalence, RC-7 cross-document identity, LLM/provider calls, automatic summarization, parser/OCR/layout, embeddings/ANN/vector database or autonomous planner is introduced.

Telemetry is only counts/resource references. It is not truth probability, confidence, evidence sufficiency or comprehension.

## 7. Secret/privacy boundary

Credentials and credential-bearing DSNs must not enter profiles, bundles, receipts, logs, issues or Notion. Reader RC-1/RC-2/RC-3/RC-4/RC-5/RC-6 retain no source body. Relation sides, working sets and summaries inherit the exact source restriction/sensitivity context.

At the merged code checkpoint `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, PR #519 closed Issue #504 with a bounded, content-free lineage and cascade-recovery contract. SQLite schema v7 stores `fact_lineage` (`derived_fact_id`, `source_fact_id`, `created_at`) and `erasure_cascade_targets` (`source_fact_id`, `dependent_fact_id`, `captured_at`). The production registration path is an authenticated curator supersede operation requiring explicit confirmation of exactly one source. Ordinary conflict `SUPERSEDE` does not establish causality; a previously independent fact cannot acquire lineage retroactively. A cascade uses durable L1 IDs and captured legacy L3-only targets; pending cascade intent is retained until descendant cleanup completes. Physical L3 projection remains a separate, retryable store operation, not a distributed transaction.

The fix is not complete lineage across every producer path, does not support multi-source lineage, and does not prove distributed atomicity/exactly-once or global deletion of backups, exports, remote/provider copies or independent stores. Recovery is not new admission; no automatic re-formation or re-ingestion of erased knowledge is implemented or authorized. Draft PR #518 remains a separate conflicting candidate with `erasure_cascade_targets(parent_id, derived_id)` rather than the merged `(source_fact_id, dependent_fact_id, captured_at)` schema; coordinate a reviewed schema migration before combining. The user-reported independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved because scenario names/logs were not supplied. This reconciliation did not rerun those scenarios or any runtime suite.

## 7A. PR #519 durable lineage and cascade boundary

SQLite schema v7 stores a single content-free source binding in `fact_lineage` and snapshots legacy L3-only dependent IDs in `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Only the authenticated curator path with explicit confirmation for one source registers the supported production lineage. Ordinary conflict `SUPERSEDE` is not proof of cause. Cascade continuation consumes durable L1 lineage and legacy target snapshots; the operation journal preserves unfinished work, while graph projection is separately retried.

This does not establish lineage coverage for every producer, multi-source lineage, cross-store atomicity or distributed exactly-once. Recovery is not a fresh Guardian/TruthGate admission. Deletion from the active local stores is not deletion of backups, exports, remote systems, provider copies or independent databases. No automatic re-formation/re-ingest or GDPR compliance is claimed. Draft PR #518 has an incompatible schema under the same table name and requires a separately reviewed migration before any integration. The user-reported independent-acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved and was not rerun in this documentation task.

## 8. Authority table

| Event | What it proves | What it does not prove |
|---|---|---|
| Reader artifact exists | bounded source-linked observation | truth/admission/comprehension |
| structural node exists | caller-supplied document metadata | confidence/truth/importance |
| Reader pass completes | targets received explicit legal outcomes | comprehension/truth/admission |
| RC-4 candidate exists | proposition is anchored to eligible Reader context | verified fact/admitted evidence |
| RC-5 relation exists | caller registered an auditable relation suspicion between valid RC-4 candidates | confirmed contradiction, winner, evidence sufficiency, truth or Canon membership |
| RC-6 working set exists | valid direct RC-4 leaves were deterministically grouped under explicit resource budgets | comprehension, semantic identity, evidence sufficiency or admission |
| RC-6 SUMMARY exists | caller supplied synthesis tied directly to an unchanged working-set leaf provenance snapshot | source text, verified fact, evidence or Canon membership |
| record stored in L3 | physical persistence | strict Canon membership |
| retrieval result | candidate relevance | evidence sufficiency |
| PostgreSQL import succeeds | transactional import | runtime activation |
| exact equivalence receipt | approved dataset equality | production readiness/cutover |

## 9. Current non-claims

Crystal does not claim active PostgreSQL runtime, automatic migration/switching, accepted ANN production quality, cutover/rollback/dual-write, production multi-tenancy, distributed exactly-once coordination, dedicated/full autonomous Reader runtime, automatic summarization, RC-7 cross-document reading/identity, automatic semantic contradiction resolution, security/legal/GDPR certification or awarded NLnet funding.

## 10. Detailed English sources

- [Full architecture](./ARCHITECTURE.md)
- [Architecture overview](./ARCHITECTURE_OVERVIEW.md)
- [Reader Core architecture contract](./architecture/READER_CORE_ARCHITECTURE.md)
- [Implementation status](./IMPLEMENTATION_STATUS.md)
- [Inactive PostgreSQL import](./architecture/POSTGRESQL_INACTIVE_IMPORT.md)
