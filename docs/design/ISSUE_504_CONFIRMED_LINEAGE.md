# Issue #504 — confirmed lineage and bounded cascade erasure

<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

## Current merged contract — PR #519 (`main@b663aa8eeb78569337b2353f0462fe230ea913cf`)

PR #519 merged on 2026-11-29 and Issue #504 closed. SQLite schema v7 stores content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` and `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. The supported production producer is the authenticated curator supersede operation with explicit confirmation of one source. Ordinary conflict `SUPERSEDE` does not establish lineage; independent facts cannot be bound retroactively. Cascade recovery consumes durable lineage and target snapshots; recovery is not a new admission, and physical L3 projection remains a separate operation.

This does not prove lineage completeness across producers, multi-source support, distributed atomicity/exactly-once, global deletion of backups/exports/remote copies, or legal/GDPR compliance. Automatic re-formation/re-ingest of erased knowledge is not implemented or authorized. Draft PR #518 remains a separate incompatible-schema candidate (`parent_id`, `derived_id`) and must not be combined without a reviewed schema migration/unification. The user-reported independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved and was not rerun in this documentation task. Exact-main CI run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) passed 9/9; it is hosted evidence for `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, not local execution.

## Historical pre-merge proposal and evidence (preserved below)

The status, source checkpoint and local candidate test results in the following historical record describe the pre-merge branch/base only. They must not be read as the current merge state or as a new test run.

- **Status:** Proposed and implemented on branch `fix/crystal-issue-504-lineage-cascade`; not merged and not current `main` behavior.
- **Initial implementation commit:** `a74f831a96622b7ed67a0441381fdf60cf39cc40`.
- **Base:** `main@d511793fa6750fb7afcf0703bd279a5c3294017f`.
- **Issue:** [#504](https://github.com/velantrian/velantrim-exocortex-crystal/issues/504) (open at the time of this proposal).
- **Scope:** one explicitly confirmed source per derived fact; multi-source lineage is a separate decision.

At the historical pre-merge checkpoint, this note described a proposal only. PR #519 subsequently merged the bounded behavior summarized above. Neither the historical proposal nor the merge is a claim of GDPR compliance.

## Problem

On the verified base, `erase_fact(..., cascade=True)` can only follow `DERIVED_FROM` graph edges that still exist when erasure begins. The normal ingestion, Reader, and consolidation flows do not register those causal edges. A plain erasure also removes incident graph edges, so a later cascade cannot reliably reconstruct the dependency. Inferring dependency from matching text, metadata, a `SUPERSEDE` disposition, or graph proximity would risk erasing facts that are independent.

## Proposed decision

Add a narrow, explicit producer path rather than treating every replacement or conflict decision as derivation:

1. **Authenticated caller and scoped capability.** `POST /review/supersede` receives an authenticated `CuratorPrincipal`. The action requires `RESOLVE_SUPERSEDE` and scope over both the existing source and the new fact. The audit actor is taken from the principal, not trusted from the request body.
2. **Explicit one-source confirmation.** The request must provide a boolean `source_dependency_confirmed`. The curator confirms whether the replacement depends on exactly `old_fact_id`. `true` records the relation; `false` creates an independent replacement with no `DERIVED_FROM` relation. The source must exist, be unrestricted, and be `Validated`; the replacement ID must be fresh.
3. **Canonical creation and audit.** The authenticated API bridge in `core.curator_runtime.py` dispatches to `core.review.supersede()`. That review operation applies the existing Guardian/TruthGate admission path and stages a content-light curator audit event with the principal actor, source ID, reason, and confirmation value.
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
- Draft PR #518 independently proposes interrupted-cascade recovery, also changes `core/erasure.py`, and is based on an older main SHA. Its DDL declares `erasure_cascade_targets(parent_id, derived_id)`; this candidate declares the same table name with `source_fact_id`, `dependent_fact_id`, and `captured_at`. Because both use `CREATE TABLE IF NOT EXISTS`, the schemas do not reconcile automatically and later reads/writes would be incompatible if combined without a migration/unification. Coordinate both branches before either is merged.
- A previous independent acceptance result reported by the user was `142 passed` and `3 additional scenarios failed`; the failing scenario names/logs were not available to map them to the current suite. The local full gate below does not resolve that unidentified discrepancy.

## Evidence on the unmerged candidate

All new regression data is synthetic. The final local Python 3.12.3 run (2026-11-29) used the CI coverage threshold:

```bash
.venv/bin/python -m pytest tests/ --cov=. --cov-fail-under=100 -q
# 2759 passed, 13 skipped, 42 warnings; 13,778 statements, 0 missed; 100.00% coverage

.venv/bin/python -m pytest tests/test_issue504.py tests/test_api.py -q --no-cov
# 82 passed, 3 warnings

.venv/bin/python -m pytest -q --no-cov \
  tests/test_issue504.py::test_issue504_repeat_ingest_has_one_l1_and_sqlite_l3_relation \
  tests/test_issue504.py::test_issue504_incomplete_cascade_survives_child_failure_and_reopen \
  tests/test_issue504.py::test_issue504_legacy_l3_targets_survive_ordinary_erase_for_later_cascade
# 3 passed

.venv/bin/ruff check core scripts prototypes utils *.py
# All checks passed (Ruff 0.15.21)
git diff --check
# passed
```

The first full run before the final tombstone regression passed 2755 tests and skipped 13, but failed the coverage threshold because `core/erasure.py:79` was the sole missed statement (99.99%). A parameterized synthetic regression now exercises tombstoned source and derived endpoints; the complete rerun above passed with zero missed statements. The final rerun also includes both legacy writer/erasure interleavings and a real fresh-process test that drains and retries a failed curator projection from the same durable SQLite L1/L3 files. Additional local gates passed: docs status and all D1–D5 source/translation checkers; Ring Zero mutation gate (7/7 mutants killed); JSONL integrity (63 chunks); evaluation quality gate (22 cases, passed); pinned Bandit and pip-audit checks in an isolated CI-like environment (`No known vulnerabilities found`). The evaluation run used a temporary storage profile because this sandbox already has a durable profile configured. Gitleaks, Python 3.11, and Docker are not locally available; hosted CI must be resolved from the exact final PR head, as this note records local evidence only.

Key end-to-end coverage includes `test_issue504_confirmed_supersede_origin_cascades_end_to_end` and `test_authenticated_curator_supersede_endpoint_records_lineage_and_cascades`. `test_issue504_curator_projection_resumes_in_fresh_process` starts a separate Python process after an injected L3 failure, drains the durable decision journal, retries the same supersede request, and verifies one audit/lineage decision and the projected edges after reopening the graph. Thread-controlled races verify curator projection versus erasure, legacy-writer-first capture, and erasure-first tombstone rejection; the legacy graph-only writer and erasure share the projection/erasure fence, and `record_derivation()` rejects tombstoned source or derived endpoints. There is still no dedicated process-level concurrent-race test; SQLite `BEGIN IMMEDIATE` provides the intended cross-process fence. The previous user-reported independent acceptance result (`142 passed, 3 additional scenarios failed`) remains unresolved because the failing names/logs were not provided.

## Historical publication and status rule — before PR #519 merge

The PR description is intended to contain `Closes #504`, which takes effect only if that PR is merged. No merge, issue closure, or production-status advancement is part of this proposal. `docs/STATUS.md`, `docs/IMPLEMENTATION_STATUS.md`, `TEST_REPORT.md`, and the implementation manifest remain unchanged because they describe merged/current evidence, not this unmerged branch.

## Historical follow-up hardening for the pre-merge review candidate (2026-11-28)

The unmerged candidate now includes three additional crash/lineage protections:

1. SQLite schema v7 adds `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`, a content-free source/dependent-ID snapshot. Before erasure removes a graph node, the legacy `DERIVED_FROM` incoming targets are captured while the L1 `BEGIN IMMEDIATE` fence is held. The snapshot survives a non-cascade erase and can seed a later `cascade=True`; the durable erasure outbox retains cascade work until descendants finish, including across a restart. The v6→v7 migration is additive and does not store claim text. This exact table name conflicts with draft PR #518's `(parent_id, derived_id)` schema; `CREATE TABLE IF NOT EXISTS` is insufficient to integrate the branches, so schema unification/migration is a pre-merge blocker.
2. Re-ingesting an existing fact without lineage cannot retroactively attach a source. An identical same-source retry remains idempotent; changing a known source or supplying a source for a previously independent row is rejected. Provenance comes from an explicit trusted argument, never user metadata.
3. Authenticated curator supersede uses the existing SQLite review-decision journal rather than a separate queue. One transaction stages the candidate/source ESM transitions, optional `fact_lineage` row, immutable audit event and a content-light projection command containing the desired graph edge(s). The graph itself is a separate store: projection is idempotent and retryable through the existing review projection drain, so the journal records durable intent but does not claim a cross-store atomic commit.

The curator retry uses a deterministic operation ID; retry after a failed L3 projection reuses the same decision and audit proof instead of creating a second supersede decision or lineage edge. Projection-attempt audit events may be appended separately as operational history. Candidate journal staging now uses the exact revision snapshot passed to Guardian/TruthGate and refuses to promote a fact changed during those gates. Physical curator projection holds the shared `_FACTS_WRITE_LOCK` and SQLite `BEGIN IMMEDIATE` fence from participant/tombstone validation through graph node/edge writes; erasure takes the same fence before installing tombstones. The legacy graph-only `record_derivation()` path uses this same fence and checks both endpoint tombstones before adding a graph edge. Projection completion is journaled only after releasing the fence, avoiding a nested write lock. Ordinary conflict `SUPERSEDE` remains unrelated to causal confirmation. These guarantees are bounded by the tested SQLite and graph adapters; distributed exactly-once behavior is not claimed.

The three core acceptance cases are: a repeat ingest cannot alter an independent fact's origin; a failed cascade/reopened storage recovery preserves the obligation and eventually removes descendants; and a plain deletion of a legacy L3 source followed by `cascade=True` still erases its dependent while retaining an independent control. The added concurrency cases cover admission-revision mutation, curator projection versus erasure, both legacy writer/erasure orderings, and refusal to write a legacy edge when either endpoint is tombstoned. A separate-process recovery case covers failed curator projection across process restart. All use synthetic IDs and claims.

This paragraph records the pre-merge candidate state only. PR #519 later merged the bounded schema/behavior described at the top of this document. The detailed candidate test results remain historical evidence and are not a new test run from this documentation task.
