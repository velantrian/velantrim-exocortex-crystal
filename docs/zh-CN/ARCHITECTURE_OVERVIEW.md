<!-- translation-source: docs/ARCHITECTURE_OVERVIEW.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/ARCHITECTURE_OVERVIEW.md@208f1c772ee3a112cb803d2413c120bef23adb05 -->
<!-- current-translation-source: docs/ARCHITECTURE_OVERVIEW.md@5e6301f0eaee1a6c85d8543be89dc2e606dc05a8 -->
<!-- d3-locale: zh-CN -->
<!-- d3-boundary: physical-l3-not-strict-canon -->
<!-- d3-boundary: public-query-read-only -->
<!-- d3-boundary: postgresql-active=false -->
<!-- d3-nonclaim: import-is-not-activation -->
<!-- d3-nonclaim: nlnet-not-awarded -->
<!-- d3-reader: rc1-skeleton-implemented -->
<!-- d3-reader: rc2-structural-map-implemented -->
<!-- d3-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d3-reader: rc4-proposition-extraction-implemented -->
<!-- d3-reader: rc5-relation-candidates-implemented -->
<!-- d3-nonclaim: dedicated-reader-core-not-implemented -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
# 🇨🇳 Crystal 架构概览

## 🧠 核心原则

Crystal 将 **Discovery、Evidence、Authority、Canon、Presentation** 分离。Reader 可以产生 candidate，但不能因为 retrieval、similarity、ranking 或 typed inspection 而获得 truth authority。

```text
📥 Sources
   ↓
📖 Reader RC-1 → RC-2 → RC-3 → RC-4 → RC-5 → RC-6 → RC-7
   ↓
🔎 RC-9 deterministic lexical PRE-ADMISSION candidate discovery
   ↓
🧬 RRTIC-v1 typed inspection contract
   ↓
🧾 evidence / admission boundary
   ↓
🛡 Guardian → TruthGate
   ↓
🏛 physical L3 → TrustSnapshot → CanonicalView → strict Canon
   ↓
💬 grounded answer / bounded refusal
```

## 📖 Reader layers

- **RC-1**：source-linked Reader skeleton；
- **RC-2**：version-bound Structural Document Map；
- **RC-3**：bounded multi-pass mechanics；
- **RC-4**：source-linked proposition extraction；
- **RC-5**：typed relation candidates；
- **RC-6**：bounded long-context working-set strategy；
- **RC-7**：explicit cross-document candidates；
- **RC-9**：deterministic lexical **PRE-ADMISSION** candidate discovery。

```text
coverage != comprehension proof
pass completion != comprehension proof
working-set coverage != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
```

RC-7 不提供 automatic semantic matching。RC-9 也不是 evidence admission、identity engine 或 Canon authority。

## 🔬 Post-RC-9 research

```text
RC-9 lexical baseline
        ↓
Comparator v1
semantic recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
RRTIC-v1
architecture contract only
```

Comparator classification：`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。  
NLI classification：`NLI_NEUTRAL_FILTER_GATE_FAILED`。

RRTIC-v1 是 model-free typed inspection contract，不是 runtime model、reranker、NLI engine、semantic retrieval engine、proposition identity engine、Evidence Admission authority、adjudicator 或 Canon writer。

## 🛡 Authority roles

```text
Guardian      = structural integrity / structural policy boundary
TruthGate     = L3 admission authority
TrustSnapshot = deny-dominant reconciliation surface
CanonicalView = strict trusted read-time projection
TRACE         = provenance / replay evidence, not proof of truth
```

Guardian 不是 truth oracle。`physical L3 != strict Canon`。

## 💬 Public query boundary

```text
HTTP /ask
CLI ask
MCP search
     ↓
core.query_pipeline.query()
     ↓
strict read-only canonical projection
```

Public query 不创建 facts、不改变 ESM、不写入 L3。Explicit ingest/review 是独立 write path。

## 💾 Storage

```text
SQLite ordinary local-first = ACTIVE
PostgreSQL/pgvector import/equivalence target = INACTIVE
active=false
successful import != backend activation
```

PostgreSQL/pgvector surface 不提供 automatic backend switching、Reader activation、ANN acceptance、cutover、rollback 或 dual-write。

## 🛡 Authority Firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
```

## 💶 Grant

NLnet NGI0 Commons Fund：**submitted / not selected / not awarded**。约 €50,000 仅是 planning context，不是 approved funding。

更详细的英文架构合同：[`docs/ARCHITECTURE.md`](../ARCHITECTURE.md)。简体中文 storage/authority 说明：[`STORAGE_AND_AUTHORITY_BOUNDARIES.md`](./STORAGE_AND_AUTHORITY_BOUNDARIES.md)。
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

## 🔄 Post-519 当前状态（文档 reconciliation）
当前源代码基线为 `main@b663aa8eeb78569337b2353f0462fe230ea913cf`：PR #519 已合并，Issue #504 已关闭。简体中文文档 reconciliation 仍在独立的未合并 Draft PR 中，状态为 **IN_PROGRESS / reviewer check pending**；这不是 runtime、schema 或 authority 变更。旧的 `CURRENT`、source/hash 与 translation-status markers 仅作为 historical checkpoint provenance 保留。

SQLite schema v7 使用不含内容的 `fact_lineage(derived_fact_id, source_fact_id, created_at)` 与 `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`。lineage 只在 authenticated curator 的 supersede path、并且明确确认恰好一个 source 时创建；ordinary conflict `SUPERSEDE` 不证明 causality。producer paths 的完整覆盖尚未证明，multi-source lineage 不支持。bounded cascade continuation/recovery 使用 durable L1 lineage 以及 captured legacy L3-only target IDs；recovery 不是 new admission。物理 L3 projection 是独立的、可重试的 store operation，不是 distributed transaction。

本边界不声称删除 backups、exports、remote/provider copies 或 independent stores；不声称 distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance 或完整 producer coverage。PR #518 是另一个带冲突 Draft，其同名表为 `erasure_cascade_targets(parent_id, derived_id)`；未经 reviewed migration/unification 不得合并。历史 discrepancy `142 passed + 3 scenario failures` 仍为 **UNRESOLVED**，不是新测试；exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) 是既有 hosted evidence，9/9 SUCCESS，不是本次本地运行。

边界仍然是：`retrieval != evidence`；`evidence != truth`；`physical L3 != strict Canon`；`implemented != activated`；`tested != authorized`；`lineage != admission`；`recovery != new admission`。本地化 native-speaker review 未执行；Arabic RTL render 也未执行。
