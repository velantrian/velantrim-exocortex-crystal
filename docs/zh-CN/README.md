<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- current-localization-source: main@5e6301f0eaee1a6c85d8543be89dc2e606dc05a8 -->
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
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
# 🇨🇳 Crystal 简体中文文档

简体中文的公开 README 与 D1/D3/D4/D5 Reader-dependent 详细文档正在 reconciliation，当前状态为 IN_PROGRESS / reviewer check pending；历史 checkpoint 曾标记为 **post-RC-9 / post-NLI / RRTIC-v1** 架构事实。D2 reviewer/safety 与 Quick Start 的 governing source semantics 未改变，因此保持原文件不动。

## 🧭 文档路线

- Root：[`README.zh-CN.md`](../../README.zh-CN.md) — human-first 项目入口
- D1：[`QUICKSTART.md`](./QUICKSTART.md) — `IN_PROGRESS / reviewer check pending`（旧 CURRENT marker 仅为历史 provenance） · [`STATUS.md`](./STATUS.md) — `IN_PROGRESS / reviewer check pending` · [`IMPLEMENTATION_STATUS.md`](./IMPLEMENTATION_STATUS.md) — `IN_PROGRESS / reviewer check pending`
- D2：[`REVIEWER_GUIDE.md`](./REVIEWER_GUIDE.md) — `IN_PROGRESS / reviewer check pending`（旧 CURRENT marker 仅为历史 provenance） · [`SAFETY_PRIVACY_AND_FAILURES.md`](./SAFETY_PRIVACY_AND_FAILURES.md) — `IN_PROGRESS / reviewer check pending`（旧 CURRENT marker 仅为历史 provenance）
- D3：[`ARCHITECTURE_OVERVIEW.md`](./ARCHITECTURE_OVERVIEW.md) — `IN_PROGRESS / reviewer check pending` · [`STORAGE_AND_AUTHORITY_BOUNDARIES.md`](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) — `IN_PROGRESS / reviewer check pending`
- D4：[`GRANT_OVERVIEW.md`](./GRANT_OVERVIEW.md) — `IN_PROGRESS / reviewer check pending` · [`GLOSSARY.md`](./GLOSSARY.md) — `IN_PROGRESS / reviewer check pending`
- D5：[`EXTENDED_REFERENCE_GUIDE.md`](./EXTENDED_REFERENCE_GUIDE.md) — `IN_PROGRESS / reviewer check pending`

## 📎 Historical localization compatibility

在历史 RC-6 localization checkpoint 中，简体中文 Reader-dependent 文档属于 `REFRESH_NEEDED`。这个 literal 仅作为旧的 executable provenance/compatibility evidence 保留；它**不是当前 freshness state**。上方 D1/D3/D4/D5 `CURRENT` markers 与 source hashes 是 checkpoint/provenance metadata，不是 live implementation truth。Locale freshness / inventory 请以 [translation ledger](../TRANSLATION_STATUS.md) 为准；current technical truth 仍须依据 merged implementation、executable tests、exact CI、current English contracts 与 machine-readable implementation manifest。

## 🧠 当前 Reader 事实

```text
RC-1…RC-7 = bounded implemented Reader layers
RC-9 = deterministic lexical PRE-ADMISSION candidate discovery
Comparator v1 = frozen evaluation · discrimination gate FAIL
NLI neutral-filter v1 = frozen evaluation · recall-safety gate FAIL
RRTIC-v1 = architecture contract only · no runtime authorization
```

```text
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
physical L3 != strict Canon
```

English 仍是 primary/source language。机器状态与 translation freshness 请以 [Localization policy](../LOCALIZATION_POLICY.md) 和 [Translation status](../TRANSLATION_STATUS.md) 为准；AI/agent 应从 [Special for AI](../ai/README.md) 进入。

## 🔄 Post-519 当前状态（文档 reconciliation）
当前源代码基线为 `main@b663aa8eeb78569337b2353f0462fe230ea913cf`：PR #519 已合并，Issue #504 已关闭。简体中文文档 reconciliation 仍在独立的未合并 Draft PR 中，状态为 **IN_PROGRESS / reviewer check pending**；这不是 runtime、schema 或 authority 变更。旧的 `CURRENT`、source/hash 与 translation-status markers 仅作为 historical checkpoint provenance 保留。

SQLite schema v7 使用不含内容的 `fact_lineage(derived_fact_id, source_fact_id, created_at)` 与 `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`。lineage 只在 authenticated curator 的 supersede path、并且明确确认恰好一个 source 时创建；ordinary conflict `SUPERSEDE` 不证明 causality。producer paths 的完整覆盖尚未证明，multi-source lineage 不支持。bounded cascade continuation/recovery 使用 durable L1 lineage 以及 captured legacy L3-only target IDs；recovery 不是 new admission。物理 L3 projection 是独立的、可重试的 store operation，不是 distributed transaction。

本边界不声称删除 backups、exports、remote/provider copies 或 independent stores；不声称 distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance 或完整 producer coverage。PR #518 是另一个带冲突 Draft，其同名表为 `erasure_cascade_targets(parent_id, derived_id)`；未经 reviewed migration/unification 不得合并。历史 discrepancy `142 passed + 3 scenario failures` 仍为 **UNRESOLVED**，不是新测试；exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) 是既有 hosted evidence，9/9 SUCCESS，不是本次本地运行。

边界仍然是：`retrieval != evidence`；`evidence != truth`；`physical L3 != strict Canon`；`implemented != activated`；`tested != authorized`；`lineage != admission`；`recovery != new admission`。本地化 native-speaker review 未执行；Arabic RTL render 也未执行。
