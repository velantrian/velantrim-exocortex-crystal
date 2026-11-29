<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: zh-CN -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
# 安全、隐私与失败边界

**源：** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

本概览不能替代测试、安全审查或法律意见。

## Epistemic safety

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian 与 TruthGate 仍是 admission boundaries。公开 query 为 read-only；explicit
ingest 是分离的 write path。Crystal 不保证真理或零幻觉；无支撑状态应被 block、
label、refuse 或保持可审计。

## Local boundary

默认安装不强制依赖 cloud、LLM、telemetry 或 analytics。SQLite 是普通 active profile。
Durable `auto` 可选择 optional LadybugDB 或 SQLite 并锁定 choice；Mock 是明确 dev/test
state。PostgreSQL/pgvector 只是 operator inactive target，保持 `active=false`。

## Data 与 optional expansion

可存储 claims、metadata、provenance、epistemic state、graph、restrictions、
erasure/audit records、Receipts、outbox、bundles、backups 与 exports。数据只有在明确
启用 Anthropic、remote Neo4j、Wikidata、Redis、PostgreSQL migration、wider API 或
external copies 时离开 local boundary。

## Encryption 与 secrets

`VELANTRIM_ENCRYPTION_KEY` 保护 selected L1 fields，不自动覆盖 L3、backups、exports、
Receipts、logs 或 temporary files。必要时仍需 host encryption 与 key management。
Credentials 不得进入 profiles、bundles、receipts、logs、issues 或 Notion。

## API、privacy 与 erasure

API baseline 使用 authentication 与 loopback。External exposure 需要 TLS、reviewed
authentication、least privilege、limits、monitoring 与 incident handling。Access、
rectification、restriction、erasure 与 processing record 是工程控制，不是 GDPR
certification。Active store erasure 不会全局删除 independent copies。

## Safe failure responses

| 类别 | 预期行为 |
|---|---|
| Unsupported claim | block、label 或 bounded refusal |
| Read-only mutation | reject / no state change |
| Profile conflict | backend cache 前失败 |
| Missing dependency | explicit error，无 hidden Mock |
| Import failure | rollback，`active=false` |
| Evidence mismatch | verification failure |
| Receipt/audit tampering | digest/hash failure |
| Oversized migration | limits 处 fail closed |
| Network exposure | 仅 explicit 与 authenticated |
| Copy after erasure | separate inventory/deletion |

## Non-claims

Crystal 不是 security/legal/GDPR certification、arbitrary-scale proof、active PostgreSQL
runtime、automatic migration system、perfect truth guarantee、AGI/consciousness 或已获
NLnet grant 的证据。

详情：[Security](../../SECURITY.md)、[Privacy](../../PRIVACY.md)、[GDPR](../../GDPR.md)、
[Failure Modes](../FAILURE_MODES.md) 与
[英语 summary](../SAFETY_PRIVACY_AND_FAILURES.md)。

## Post-519 lineage safety boundary

PR #519 的 lineage 是 content-free、bounded 的维护能力：仅在对应 authenticated curator path 上由 curator 明确确认恰好一个 source 时创建。普通 conflict `SUPERSEDE` 不构成 causality proof；producer paths 的完整覆盖与 multi-source lineage 未被证明。`erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` 仅保存 durable IDs，支持 bounded recovery；recovery 不是 new admission，也不保证删除 backups、exports、remote/provider copies 或 independent stores。
## 🔄 Post-519 当前状态（文档 reconciliation）
当前源代码基线为 `main@b663aa8eeb78569337b2353f0462fe230ea913cf`：PR #519 已合并，Issue #504 已关闭。简体中文文档 reconciliation 仍在独立的未合并 Draft PR 中，状态为 **IN_PROGRESS / reviewer check pending**；这不是 runtime、schema 或 authority 变更。旧的 `CURRENT`、source/hash 与 translation-status markers 仅作为 historical checkpoint provenance 保留。

SQLite schema v7 使用不含内容的 `fact_lineage(derived_fact_id, source_fact_id, created_at)` 与 `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`。lineage 只在 authenticated curator 的 supersede path、并且明确确认恰好一个 source 时创建；ordinary conflict `SUPERSEDE` 不证明 causality。producer paths 的完整覆盖尚未证明，multi-source lineage 不支持。bounded cascade continuation/recovery 使用 durable L1 lineage 以及 captured legacy L3-only target IDs；recovery 不是 new admission。物理 L3 projection 是独立的、可重试的 store operation，不是 distributed transaction。

本边界不声称删除 backups、exports、remote/provider copies 或 independent stores；不声称 distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance 或完整 producer coverage。PR #518 是另一个带冲突 Draft，其同名表为 `erasure_cascade_targets(parent_id, derived_id)`；未经 reviewed migration/unification 不得合并。历史 discrepancy `142 passed + 3 scenario failures` 仍为 **UNRESOLVED**，不是新测试；exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) 是既有 hosted evidence，9/9 SUCCESS，不是本次本地运行。

边界仍然是：`retrieval != evidence`；`evidence != truth`；`physical L3 != strict Canon`；`implemented != activated`；`tested != authorized`；`lineage != admission`；`recovery != new admission`。本地化 native-speaker review 未执行；Arabic RTL render 也未执行。
