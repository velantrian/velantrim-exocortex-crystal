<!-- d2-source-contract: CURRENT -->
<!-- d2-source-scope: reviewer-security-privacy-failure -->
# Safety, Privacy and Failure Boundaries

**Historical status record date:** 2026-08-08\

**Historical post-#519 technical checkpoint:** `main@b663aa8eeb78569337b2353f0462fe230ea913cf` · PR #519 merged · Issue #504 closed at that checkpoint
**Historical exact-main hosted CI:** [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855), 9/9 SUCCESS (retained hosted evidence, not the current main run).

## Current publication checkpoint — 2026-11-30

Current GitHub `main` is `383926ec7981462e60bad62c8334f1d5a5ede4e0`; PR #520 is `MERGED` (final PR head `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741`). Exact-main post-merge hosted CI [46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) completed 9/9 `SUCCESS`; this is hosted evidence, not a local run.

All ten language scopes remain `IN_PROGRESS`; native-speaker certification was not performed; Arabic RTL/bidi visual review is `NOT TESTED`; the historical `142 passed + 3 scenario failures` discrepancy remains `UNRESOLVED`. No local runtime suite was run for this documentation-only task.

**Audience:** users, reviewers and operators who need one stable safety-oriented overview.  
**Detailed sources:** [`SECURITY.md`](../SECURITY.md), [`PRIVACY.md`](../PRIVACY.md),
[`GDPR.md`](../GDPR.md), [`FAILURE_MODES.md`](./FAILURE_MODES.md) and the
[threat model](./security/threat-model.md).

This document is a translation-oriented summary. It does not replace executable tests,
security review, legal analysis or the detailed English contracts.

## 1. Authority and epistemic safety

```text
physical L3 storage != strict Canon
retrieval score      != evidence
model output         != verified world fact
migration bundle     != claim evidence
successful import    != backend activation
```

Guardian and TruthGate remain the admission boundaries. Public query surfaces are read-only;
explicit ingest is a separate write path. Curator override is explicit, attributed and
audited rather than a silent change to TruthGate policy.

Crystal does not guarantee truth or zero hallucinations. Its measurable goal is that
unsupported material is blocked, labelled, refused or auditable instead of being silently
promoted.

For public factual answer grounding, a `VERIFIED` fact must retain qualifying replayable evidence bound to the exact `TrustSnapshot`-resolved claim (#464). A matching fact ID, historical verdict or sealed receipt is not enough; loss of current support does not prove falsity. This is a read-authority condition, not a new admission or a rewrite of historical decisions.

## 2. Default local trust boundary

The default installation has no mandatory cloud, LLM, telemetry or analytics dependency.
The ordinary documented active profile is SQLite. A durable `auto` selection may choose
optional LadybugDB when installed, otherwise SQLite, and then locks the selected backend and
non-secret locator in a durable profile. Ephemeral Mock is explicit development/test state,
not an automatic durable fallback.

PostgreSQL/pgvector is not a normal runtime backend. It is an optional operator-only inactive
import/equivalence target with `active=false`.

## 3. Data that can be stored

Depending on enabled components, local state can include:

- claims, metadata, source/provenance and epistemic state;
- graph nodes and edges in physical L3;
- review, restriction, erasure and audit records;
- receipts and cited fact identifiers;
- outbox/retry state;
- migration profiles, bundles, verification receipts and temporary files;
- backups and operator-created exports.

A local-first design does not make personal data harmless. Operators must classify stored
content, protect filesystem paths, control access and account for every copy.

## 4. Optional boundary expansion

Data can leave the device or local process only through explicit operator choices, including:

- Anthropic/Claude generation, which sends selected context to an external API;
- remote Neo4j or another explicitly configured server backend;
- Wikidata/network adapters;
- Redis or other networked queue configuration;
- PostgreSQL migration/import against a configured server;
- wider HTTP API binding or a reverse proxy;
- user-created backups, bundles or exports copied elsewhere.

A sentence-transformers model may download weights on first use, but inference is local.
Optional adapters have their own dependency, credential, retention and provider risks.

## 5. Encryption and secret limits

`VELANTRIM_ENCRYPTION_KEY` can protect selected L1 personal-data fields at rest. With the
optional `cryptography` package, Fernet is used; otherwise the project provides a
standard-library authenticated fallback. This control is off by default and does not cover
every physical L3 backend, backup, export, receipt, log or temporary file. Host disk
encryption and operational key management remain necessary where sensitivity requires them.

Passwords, tokens and credential-bearing connection strings must never enter storage
profiles, migration bundles, receipts, application logs, public issues or Notion.

## 6. HTTP and container safety

The optional API requires authenticated use and binds to loopback in the documented default.
The Docker stack is designed to fail closed without an API token and run as a non-root user.

Before any wider exposure, require:

- TLS and independently reviewed authentication;
- least-privilege filesystem and database permissions;
- secret rotation and protected configuration;
- rate/resource limits, monitoring and incident handling;
- tested backup, restore and deletion procedures.

The repository does not claim production IdP integration, complete multi-tenancy or security
certification.

## 7. Privacy operations and limits

Crystal provides mechanisms for access/export, rectification/supersession, processing
restriction, erasure and a record of processing. These are engineering controls, not legal
certification.

Erasure from the active local store does not automatically erase:

- backups or exported bundles;
- operator-copied databases;
- remote systems or third-party providers;
- already emitted logs or receipts where retention policy requires separate handling.

Operators need an inventory and deletion policy for those copies.

### Bounded memory-lifecycle maintenance

At the merged code checkpoint `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, PR #519 closed Issue #504 with a bounded, content-free lineage and cascade-recovery contract. SQLite schema v7 stores `fact_lineage` (`derived_fact_id`, `source_fact_id`, `created_at`) and `erasure_cascade_targets` (`source_fact_id`, `dependent_fact_id`, `captured_at`). The production registration path is an authenticated curator supersede operation requiring explicit confirmation of exactly one source. Ordinary conflict `SUPERSEDE` does not establish causality; a previously independent fact cannot acquire lineage retroactively. A cascade uses durable L1 IDs and captured legacy L3-only targets; pending cascade intent is retained until descendant cleanup completes. Physical L3 projection remains a separate, retryable store operation, not a distributed transaction.

The fix is not complete lineage across every producer path, does not support multi-source lineage, and does not prove distributed atomicity/exactly-once or global deletion of backups, exports, remote/provider copies or independent stores. Recovery is not new admission; no automatic re-formation or re-ingestion of erased knowledge is implemented or authorized. Draft PR #518 remains a separate conflicting candidate with `erasure_cascade_targets(parent_id, derived_id)` rather than the merged `(source_fact_id, dependent_fact_id, captured_at)` schema; coordinate a reviewed schema migration before combining. The user-reported independent acceptance discrepancy `142 passed + 3 scenario failures` remains unresolved because scenario names/logs were not supplied. This reconciliation did not rerun those scenarios or any runtime suite.

See [Current Status](./STATUS.md) and [Known Risks](./ai/KNOWN_RISKS.md).

## 8. Failure-mode matrix

| Failure class | Expected safe behaviour | Current boundary |
|---|---|---|
| Unsupported claim | block, label or bounded refusal | Guardian/TruthGate and strict grounding |
| Read-only query mutation | reject/no state change | public query contract and tests |
| Storage profile conflict | fail before backend cache | durable profile checksum/locator lock |
| Optional dependency absent | explicit bounded error | no silent durable Mock fallback |
| Migration/import failure | transaction rollback, inactive target | `active=false`, no cutover |
| Evidence mismatch | verification failure | independent hash/count/byte checks |
| Receipt/audit tampering | verification failure | digest/hash-chain replay |
| Oversized migration input | fail closed at limits | bounded record/dataset/aggregate limits |
| Network exposure | operator-controlled and authenticated | loopback default, TLS required externally |
| Personal-data copy survives | separate inventory/deletion required | active-store erasure is not global erasure |
| Optimizer/research concept weakens safety | no runtime authority | research/RFC material is non-normative |

## 9. Explicit non-claims

Crystal is research-grade open infrastructure. It is not:

- a security, legal or GDPR certification;
- proof of production readiness or arbitrary scale;
- an active PostgreSQL runtime or automatic migration system;
- a guarantee of perfect truth, zero model error or zero hallucinations;
- AGI, consciousness or a biological-brain implementation;
- evidence of an awarded NLnet grant.

## 10. Reporting

Do not publish secrets, private data or exploitable details in public issues. Report a
security problem through the repository security-reporting channel and include the affected
commit, component, reproduction, impact and proposed mitigation without exposing sensitive
material.
