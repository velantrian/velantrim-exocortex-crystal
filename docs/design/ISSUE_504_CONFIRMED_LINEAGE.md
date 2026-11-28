# Issue #504 — explicit lineage for confirmed supersede (proposal)

- **Status:** Proposed and implemented on branch `fix/crystal-issue-504-lineage-cascade`; not merged and not current `main` behavior.
- **Code commit:** `a74f831a96622b7ed67a0441381fdf60cf39cc40`.
- **Base:** `main@d511793fa6750fb7afcf0703bd279a5c3294017f`.
- **Issue:** [#504](https://github.com/velantrian/velantrim-exocortex-crystal/issues/504) (open at the time of this proposal).
- **Scope:** one explicitly confirmed source per derived fact; multi-source lineage is a separate decision.

This note describes a proposed contract only. It does not make the behavior part of merged Crystal, establish GDPR compliance, or authorize merge or issue closure.

## Problem

On the verified base, `erase_fact(..., cascade=True)` can only follow `DERIVED_FROM` graph edges that still exist when erasure begins. The normal ingestion, Reader, and consolidation flows do not register those causal edges. A plain erasure also removes incident graph edges, so a later cascade cannot reliably reconstruct the dependency. Inferring dependency from matching text, metadata, a `SUPERSEDE` disposition, or graph proximity would risk erasing facts that are independent.

## Proposed decision

Add a narrow, explicit producer path rather than treating every replacement or conflict decision as derivation:

1. **Authenticated caller and scoped capability.** `POST /review/supersede` receives an authenticated `CuratorPrincipal`. The action requires `RESOLVE_SUPERSEDE` and scope over both the existing source and the new fact. The audit actor is taken from the principal, not trusted from the request body.
2. **Explicit one-source confirmation.** The request must provide a boolean `source_dependency_confirmed`. The curator confirms whether the replacement depends on exactly `old_fact_id`. `true` records the relation; `false` creates an independent replacement with no `DERIVED_FROM` relation. The source must exist, be unrestricted, and be `Validated`; the replacement ID must be fresh.
3. **Canonical creation and audit.** The bridge calls `core.reconcile.supersede()`, which retains the existing Guardian/TruthGate admission path. A content-light curator audit event records the principal actor, source ID, reason, and confirmation value.
4. **Durable, content-free lineage.** SQLite `fact_lineage` stores `derived_fact_id`, `source_fact_id`, and `created_at`, not claim text or user metadata. A derived ID has one immutable source binding: an identical retry is idempotent and a conflicting rebind fails. The ID relation deliberately survives deletion of a fact so a later cascade can still traverse through an erased intermediate node.
5. **Lineage is not admission.** Recording the relation is separate from requesting its L3 projection. A lineage row does not validate a fact, admit evidence, grant Canon membership, or authorize a graph write; L3 projection remains subject to the existing admission state.
6. **Erasure uses durable links.** `erase_fact(source, cascade=True)` traverses the L1 lineage IDs and compatible legacy L3-only `DERIVED_FROM` edges, then deletes the reachable records. Non-cascade erasure does not erase dependents. The content-free lineage IDs are retained in this iteration; cleanup is deferred until no cascade or recovery work can need them.
7. **Interrupted cascade remains recoverable.** A cascade's versioned erasure intent is retained until descendant processing completes. Acknowledgement is bound to the matching work ID, preventing an older completion from clearing newer erasure work. SQLite and a separate L3 backend are not one distributed transaction; L3 projection/recovery remains explicit and idempotent.

The ordinary conflict route `core.review` → `apply_conflict_decision()` remains a distinct operation. `SUPERSEDE` records the conflict disposition (`SUPERSEDED_BY`) but does not, by itself, confirm causal dependence or create `DERIVED_FROM` lineage.

## Alternatives considered

- **Infer lineage for every `SUPERSEDE`: rejected.** A conflict winner/replacement can be independent; the disposition does not prove derivation.
- **Rely only on callers invoking `record_derivation()`: rejected as the sole contract.** That does not provide a shipped, authorized producer path and leaves provenance dependent on a manual follow-up call.
- **Keep lineage only in L3: rejected.** Erasing a node removes incident graph edges, and separate L1/L3 stores do not share a transaction; L1 needs a durable, content-free source-ID relation for cascade traversal.
- **Infer lineage from claim text or arbitrary metadata: rejected.** Similarity and user-controlled metadata are not authority to declare dependency.
- **Support multiple sources now: deferred.** Cardinality, confirmation UX, conflict handling, audit representation, and cascade semantics require a separate decision; this proposal does not guess.

## Boundaries and residual risks

- Only the authenticated, explicitly confirmed supersede path is added as a production registration path. This is not blanket coverage for all ingest, Reader, summary, or consolidation producers.
- Only one source per derived fact is supported. No semantic identity or automatic causal inference is added.
- The lineage table stores content-free IDs but retains them after erasure in this iteration; retention/garbage-collection policy needs later review.
- Curator lease coordination remains process-local under the existing ADR-018 contract; no distributed lock or multi-tenant authorization claim is added.
- This change is not a legal assessment or GDPR certification. Operators remain responsible for copies in backups, exports, remote systems, and other processes.
- Draft PR #518 independently proposes interrupted-cascade recovery and also changes `core/erasure.py`; it is based on an older main SHA and remains unmerged. The two changes have distinct scope but need explicit review/coordination before either is merged together with the other.
- A previous independent acceptance result reported by the user was `142 passed` and `3 additional scenarios failed`; the failing scenario names/logs were not available to map them to the current suite. The local full gate below does not resolve that unidentified discrepancy.

## Evidence at the code commit

All new regression data is synthetic. At code commit `a74f831a96622b7ed67a0441381fdf60cf39cc40`, the recorded local checks were:

```bash
/home/ubuntu/review/venv-crystal/bin/pytest tests/ --cov=. --cov-fail-under=100
# 2734 passed, 13 skipped, 42 warnings; 13,660 statements; 100.00% coverage

.venv/bin/ruff check core scripts prototypes utils *.py
# All checks passed (Ruff 0.15.21)
```

Key end-to-end coverage includes `test_issue504_confirmed_supersede_origin_cascades_end_to_end` and `test_authenticated_curator_supersede_endpoint_records_lineage_and_cascades`. Hosted CI for the final PR head is separate evidence and must be read from GitHub; this document does not claim it passed.

## Publication and status rule

The PR description is intended to contain `Closes #504`, which takes effect only if that PR is merged. No merge, issue closure, or production-status advancement is part of this proposal. `docs/STATUS.md`, `docs/IMPLEMENTATION_STATUS.md`, `TEST_REPORT.md`, and the implementation manifest remain unchanged because they describe merged/current evidence, not this unmerged branch.
