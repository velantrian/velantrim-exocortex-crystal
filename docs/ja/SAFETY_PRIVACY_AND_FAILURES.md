<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: ja -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->

> **post-#519 reconciliation:** 英語 source `main@b663aa8eeb78569337b2353f0462fe230ea913cf` に対する状態は **IN_PROGRESS / reviewer check pending**。継承した `CURRENT`/source hash marker は historical checkpoint provenance として保持し、native-speaker review は未実施です。

# Safety・privacy・failure boundaries

**Source:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

この overview は test、security review、legal advice の代替ではありません。

## Epistemic safety

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian と TruthGate は admission boundary。public query は read-only、explicit ingest
は分離された write path です。Crystal は truth や zero hallucinations を保証せず、
unsupported state を block、label、refuse、または auditable にします。

## Local boundary

Default installation は mandatory cloud、LLM、telemetry、analytics を持ちません。
SQLite は ordinary active profile。durable `auto` は optional LadybugDB または SQLite
を選択し lock、Mock は explicit dev/test state。PostgreSQL/pgvector は operator-only
inactive target で `active=false` です。

## Data と optional expansion

claims、metadata、provenance、epistemic state、graph、restrictions、erasure/audit records、
Receipts、outbox、bundles、backups、exports を保存可能。Data は explicit Anthropic、
remote Neo4j、Wikidata、Redis、PostgreSQL migration、wide API、external copy でのみ
local boundary を出ます。

## Encryption と secrets

`VELANTRIM_ENCRYPTION_KEY` は selected L1 fields を保護し、L3、backups、exports、
Receipts、logs、temporary files 全体は自動保護しません。host encryption と key
management が必要な場合があります。credentials は profiles、bundles、receipts、
logs、issues、Notion に保存しません。

## API、privacy、erasure

API baseline は authentication と loopback。external exposure は TLS、reviewed auth、
least privilege、limits、monitoring、incident handling が必要。access、rectification、
restriction、erasure、processing record は engineering controls で GDPR certification
ではありません。active store erasure は independent copies を global に消しません。

## Safe failure responses

| Class | Expected behaviour |
|---|---|
| Unsupported claim | block, label, bounded refusal |
| Read-only mutation | reject / no state change |
| Profile conflict | backend cache 前に failure |
| Missing dependency | explicit error, no hidden Mock |
| Import failure | rollback, `active=false` |
| Evidence mismatch | verification failure |
| Receipt/audit tampering | digest/hash failure |
| Oversized migration | limits で fail closed |
| Network exposure | explicit and authenticated only |
| Copy after erasure | separate inventory/deletion |

## Non-claims

Crystal は security/legal/GDPR certification、arbitrary-scale proof、active PostgreSQL
runtime、automatic migration、perfect truth guarantee、AGI/consciousness、awarded NLnet
grant の証拠ではありません。

Details: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md), [English summary](../SAFETY_PRIVACY_AND_FAILURES.md).

## post-#519 bounded lineage and erasure boundary

英語 source の current framing: SQLite schema **v7**。`fact_lineage(derived_fact_id, source_fact_id, created_at)` と `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` は content-free です。lineage は authenticated curator の supersede path で、**明示的にちょうど1つの source を確認した場合だけ**作成されます。通常の conflict `SUPERSEDE` は causality の証明ではありません。producer path 全体の完全性は未証明で、multi-source lineage は未対応です。

bounded cascade continuation/recovery は durable L1 lineage と captured legacy L3-only target IDs を使いますが、recovery は new admission ではありません。physical L3 projection は別個の retryable operation であり distributed transaction ではありません。PR #518 は `erasure_cascade_targets(parent_id, derived_id)` という互換しない same-name schema の別 Draft で、reviewed migration/unification なしに統合しません。global-copy deletion、distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance、full producer coverage は主張しません。

`retrieval != evidence`、`evidence != truth`、`physical L3 != strict Canon`、`implemented != activated`、`tested != authorized`、`lineage != admission`、`recovery != new admission` を維持します。歴史的 discrepancy `142 passed + 3 scenario failures` は **UNRESOLVED** のままで、新しいテストではありません。exact-main hosted CI `46235582855` の 9/9 SUCCESS は既存 evidence のみで、この reconciliation は runtime tests を実行していません。

## post-V1 / #519 safety note

V1 は **COMPLETE / 100% / FREEZE-STABILITY** ですが、これは production、security、legal、GDPR certification ではありません。post-V1 の #455/#457/#458 Reader bridges は bounded pre-admission、#464 は exact resolved-claim に対する read-authority hardening です。#519 の erasure cascade は active/local scope の bounded recovery であり、backup/export/remote/provider copy の global deletion、distributed atomicity/exactly-once、automatic re-formation/re-ingest を意味しません。

この日本語 overlay は未 merge の documentation Draft PR の **IN_PROGRESS** 同期で、native-speaker review と Arabic RTL rendering は未実施です。

> 同期の基準は `main@b663aa8eeb78569337b2353f0462fe230ea913cf` で、PR #519 は merged、Issue #504 は CLOSED です。hosted main CI run `46235582855` は 9/9 SUCCESS の既存 evidence であり、この Draft のローカル実行ではありません。この文書更新は未 merge の documentation Draft PR で **IN_PROGRESS** です。
