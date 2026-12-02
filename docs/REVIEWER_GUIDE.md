<!-- d2-source-contract: CURRENT -->
<!-- d2-source-scope: reviewer-security-privacy-failure -->
# Reviewer Guide — Velantrim Exo-Cortex Crystal

**NLnet decision (2026-10-09):** `NOT_SELECTED / NOT_AWARDED`; review completed. Submission remains recorded; no award, approved budget or payment commitment.


> 🌐 🇬🇧 **English** · 🇩🇪 [Deutsch](./de/REVIEWER_GUIDE.md) · 🇫🇷 [Français](./fr/REVIEWER_GUIDE.md) · 🇪🇸 [Español](./es/REVIEWER_GUIDE.md) · 🇮🇹 [Italiano](./it/REVIEWER_GUIDE.md) · 🇷🇺 [Русский](./ru/REVIEWER_GUIDE.md) · 🇨🇳 [简体中文](./zh-CN/REVIEWER_GUIDE.md) · 🇸🇦 [العربية](./ar/REVIEWER_GUIDE.md) · 🇯🇵 [日本語](./ja/REVIEWER_GUIDE.md) · 🇮🇳 [हिन्दी](./hi/REVIEWER_GUIDE.md)

**Historical status record date:** 2026-08-08\
**Purpose:** a fast, evidence-linked review path.  
**Authority:** this guide summarizes; merged code, executable tests, exact CI,
[`TEST_REPORT.md`](../TEST_REPORT.md) and the
[implementation manifest](./status/implementation-manifest.json) are the evidence sources.

**Historical post-#519 technical checkpoint:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; PR #519 merged; Issue #504 closed at that checkpoint.
**Historical exact-main hosted CI:** [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) — 9/9 SUCCESS. Retained hosted evidence, not the current main run.

## Current publication checkpoint — 2026-11-30

Current GitHub `main` is `383926ec7981462e60bad62c8334f1d5a5ede4e0`; PR #520 is `MERGED` (final PR head `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741`). Exact-main post-merge hosted CI [46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) completed 9/9 `SUCCESS`; this is hosted evidence, not a local run.

All ten language scopes remain `IN_PROGRESS`; native-speaker certification was not performed, Arabic RTL/bidi visual review is `NOT TESTED`, and `142 passed + 3 scenario failures` remains `UNRESOLVED`. No local runtime suite was run for this documentation-only task. See [Translation Status](./TRANSLATION_STATUS.md).

## 1. What Crystal is

Crystal is public, local-first, source-grounded and auditable memory infrastructure for AI
systems. Its current verified baseline includes:

- typed claims and explicit epistemic state;
- Guardian and TruthGate admission boundaries;
- a deny-dominant strict Canon read projection over multi-status physical L3 storage;
- read-only public query surfaces and a separate explicit ingest/write path;
- tamper-evident receipts, audit records and provenance mechanisms;
- SQLite as the ordinary active local-first profile;
- bounded logical export plus optional inactive PostgreSQL/pgvector import and exact-state
  equivalence with `active=false`.

## 2. What Crystal is not

Crystal does **not** claim:

- AGI, consciousness or biological-brain equivalence;
- universal truth or zero hallucinations;
- that every graph node belongs to strict Canon;
- an active PostgreSQL runtime backend;
- automatic backend switching, cutover, rollback or dual-write;
- production multi-tenancy, legal certification, security certification or GDPR certification;
- that NLnet funding has been awarded;
- that research/RFC concepts are current runtime capabilities.

Use [`STATUS.md`](./STATUS.md) and
[`IMPLEMENTATION_STATUS.md`](./IMPLEMENTATION_STATUS.md) for the canonical implemented/future
split. If a capability is absent there, treat it as not implemented.

## 3. Reproduce the verified baseline

From a clean clone:

```bash
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

Exact mutable counts belong only in [`TEST_REPORT.md`](../TEST_REPORT.md) and the manifest;
this guide intentionally does not duplicate them.

## 4. Verify the read/write authority boundary

```text
ask / receipt / MCP inspection → read-only
explicit ingest                → admission-capable write path
curator override               → explicit, attributed and audited governance action
```

Public `ask` routes through `core.query_pipeline.query()` and must not mutate facts, ESM,
L3, outbox state, episode links, embedding identity or unknown candidates. A bounded refusal
when strict grounding is insufficient is expected safety behaviour.

`ingest` is a write path. Admission still depends on evidence, claim type, policy and
TruthGate; model output cannot certify itself as a verified world fact.

Useful checks:

```bash
velantrim invariant-check
velantrim receipt "your question" > receipt.json
velantrim verify-receipt receipt.json --strict-provenance
velantrim audit-verify
```

`invariant-check` scans at-rest state; it is not by itself proof of admission-time rejection.
The behaviour pins live in executable tests such as `tests/test_truth_gate.py` and
`tests/test_read_only_query_surfaces.py`.

For public factual answer grounding, a `VERIFIED` fact must retain qualifying replayable evidence bound to the exact `TrustSnapshot`-resolved claim (#464). A matching fact ID, historical verdict or sealed receipt is not enough; loss of current support does not prove falsity. This is a read-authority condition, not a new admission or a rewrite of historical decisions.

Reader Product Bridge v0.1 and the local UTF-8 text/Markdown and PDF source bridges v0.1 are implemented bounded post-V1 read-side components (#455, #457, #458). They prepare or execute caller-supplied bounded Reader inspection before admission; they do not authorize semantic/model execution, evidence admission, Canon writes, or production use.

### Current reviewer note — Issue #504 / PR #519

The merged implementation provides content-free one-source lineage only after explicit confirmation through the authenticated curator supersede path. Ordinary conflict `SUPERSEDE` is not causal proof. Schema v7 snapshots legacy L3-only cascade targets; unfinished cascade work can recover, but producer-path completeness and multi-source lineage are unresolved. Recovery is not a new admission, and physical L3 projection is separate. Do not infer global copy deletion, GDPR compliance, distributed exactly-once, or automatic re-formation of erased knowledge. The open Draft PR #518 uses an incompatible schema for the same target table and requires separate schema coordination.

## 5. Verify storage and migration boundaries

The ordinary documented profile is SQLite. A first durable `auto` selection may choose the
optional LadybugDB backend when installed, otherwise SQLite, and then persists the winner in
a durable storage profile. It must not silently fall back to ephemeral Mock.

PostgreSQL/pgvector support is a separate operator migration path:

```text
verified logical bundle
→ supported-version/TLS preflight
→ new inactive target schema
→ serializable import
→ independent read-only canonical re-hash
→ exact equivalence receipt
→ target remains active=false
```

Successful import or equivalence is operation evidence, not activation, backend selection,
TruthGate admission, strict Canon membership or production readiness.

Read:

- [Durable storage profile](./architecture/DURABLE_STORAGE_PROFILE.md)
- [SQLite lifecycle](./architecture/SQLITE_STORAGE_LIFECYCLE.md)
- [Inactive PostgreSQL import](./architecture/POSTGRESQL_INACTIVE_IMPORT.md)

## 6. Review security and deployment

For the optional HTTP service:

```bash
export VELANTRIM_API_TOKEN=$(python -c "import secrets;print(secrets.token_urlsafe(32))")
docker compose up --build
curl http://127.0.0.1:8000/health
```

Check that:

- startup fails closed without the required token;
- the published default is host-loopback only;
- the container runs as a non-root user;
- secrets and local databases are excluded from the image and repository;
- wider network exposure is fronted by TLS, authentication, least privilege and monitoring;
- PostgreSQL credentials or credential-bearing DSNs never enter profiles, bundles, receipts,
  logs, issues or Notion;
- test-only localhost `trust` authentication is not copied into deployment guidance.

Read [`SECURITY.md`](../SECURITY.md),
[the threat model](./security/threat-model.md) and
[deployment security](./security/DEPLOYMENT_SECURITY.md).

## 7. Review privacy and data lifecycle

Default operation has no telemetry, analytics or phone-home behaviour. Data leaves the local
trust boundary only when an operator explicitly enables an external/networked adapter,
remote backend, API exposure or migration target.

Review:

- what is stored in L0/L1/L3, receipts, audit records, bundles and backups;
- optional encryption coverage and its limits;
- access, rectification, restriction and erasure operations;
- copies outside the active store, including backups, exports and remote systems;
- network exposure and optional third-party processing.

Read [`PRIVACY.md`](../PRIVACY.md), [`GDPR.md`](../GDPR.md) and the
[D2 safety/privacy/failure summary](./SAFETY_PRIVACY_AND_FAILURES.md).

At historical checkpoint `78088e029b86d8f923178d19e9cecabd650a4f61`, #507 (#505) revalidated the process-local L0 cache against shared SQLite L1 on every `get_fact()`; #512 isolated returned records by deep copy and closed connections on schema failure; #513 refused ordinary repeat ingest of a previously restricted record before writing; #511 checked the tombstone before resolving a canonical search hit. PR #519 later closed Issue #504 with the bounded confirmed-lineage/cascade-recovery contract summarized above; interruption recovery is therefore not still an open #504 implementation proposal. Residual boundaries remain: in-flight read snapshots, other restriction/read/write paths, lineage coverage across all producers, multi-source lineage and independent copies are not erased or globally coordinated. Neither V1 scope closure nor passing CI certifies absence of post-V1 defects, legal compliance or production authorization.

Consult [Safety, Privacy and Failure Boundaries](./SAFETY_PRIVACY_AND_FAILURES.md).

## 8. Review failure behaviour

A reviewer should test fail-closed outcomes, not only successful paths:

- unsupported or self-certified claims are blocked, labelled or refused;
- malformed storage profiles and locator conflicts fail before backend caching;
- import errors roll back before activation and do not expose raw credentials;
- incomplete evidence produces abstention rather than invented grounding;
- receipt or audit tampering is detected;
- resource and size limits reject oversized migration input;
- unavailable optional dependencies fail with explicit bounded errors;
- privacy-sensitive network or storage expansion requires operator action.

The current matrix is [`FAILURE_MODES.md`](./FAILURE_MODES.md).

## 9. Grant and evidence boundary

The proposal was submitted and was **not selected**. It is **not awarded**, and no budget change is
claimed. Merged baseline work cannot be counted again as future funded delivery.

Read [`GRANT_NLNET_SCOPE.md`](./GRANT_NLNET_SCOPE.md) and the
[baseline/funded-delta matrix](./grants/baseline-funded-delta-matrix.md).

## 10. Review checklist

- [ ] Current `main` and exact CI evidence identified.
- [ ] Tests and docs-status reproduced or independently inspected.
- [ ] Read-only query boundary distinguished from explicit ingest.
- [ ] Physical L3 distinguished from strict Canon.
- [ ] Inactive PostgreSQL import distinguished from runtime activation.
- [ ] Optional network adapters and deployment exposure identified.
- [ ] Privacy copies, erasure limits and encryption coverage reviewed.
- [ ] Failure-mode and rollback behaviour inspected.
- [ ] Security/GDPR/production certification not inferred.
- [ ] Grant award or budget change not inferred.

---

> 🌐 🇬🇧 **English** · 🇩🇪 [Deutsch](./de/REVIEWER_GUIDE.md) · 🇫🇷 [Français](./fr/REVIEWER_GUIDE.md) · 🇪🇸 [Español](./es/REVIEWER_GUIDE.md) · 🇮🇹 [Italiano](./it/REVIEWER_GUIDE.md) · 🇷🇺 [Русский](./ru/REVIEWER_GUIDE.md) · 🇨🇳 [简体中文](./zh-CN/REVIEWER_GUIDE.md) · 🇸🇦 [العربية](./ar/REVIEWER_GUIDE.md) · 🇯🇵 [日本語](./ja/REVIEWER_GUIDE.md) · 🇮🇳 [हिन्दी](./hi/REVIEWER_GUIDE.md)
