<!-- translation-source: docs/EXTENDED_REFERENCE_POLICY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- current-translation-source: docs/EXTENDED_REFERENCE_POLICY.md@5e6301f0eaee1a6c85d8543be89dc2e606dc05a8 -->
<!-- d5-locale: zh-CN -->
<!-- d5-boundary: physical-l3-not-strict-canon -->
<!-- d5-boundary: retrieval-score-not-evidence -->
<!-- d5-boundary: model-output-not-source-truth -->
<!-- d5-boundary: migration-proof-not-claim-proof -->
<!-- d5-nonclaim: import-is-not-activation -->
<!-- d5-nonclaim: nlnet-not-awarded -->
<!-- d5-nonclaim: security-legal-gdpr-not-certified -->
<!-- d5-nonclaim: native-speaker-editorial-not-certified -->
<!-- d5-reader: rc1-skeleton-implemented -->
<!-- d5-reader: rc2-structural-map-implemented -->
<!-- d5-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d5-reader: rc4-proposition-extraction-implemented -->
<!-- d5-reader: rc5-relation-candidates-implemented -->
<!-- d5-nonclaim: dedicated-reader-core-not-implemented -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
# 🇨🇳 Crystal 扩展参考指南

本页是简体中文的 extended reference surface。它保留历史 RC-5 compatibility vocabulary，同时明确当前 post-RC-9 / post-NLI / RRTIC-v1 architecture truth。

## 📖 Reader progression

```text
RC-1 source-linked skeleton
→ RC-2 structural map
→ RC-3 multi-pass mechanics
→ RC-4 proposition extraction
→ RC-5 relation candidates
→ RC-6 bounded long-context working sets
→ RC-7 explicit cross-document candidates
→ RC-9 deterministic lexical PRE-ADMISSION discovery
```

RC-1…RC-7 与 RC-9 是 bounded implemented components/layers；`dedicated_reader_core=false`。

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

## 🧩 Historical RC-5 relation vocabulary

这些 presentation/inspection categories 保留为 compatibility vocabulary：

```text
POSSIBLE_CONTRADICTION
EXCEPTION
QUALIFICATION
TENSION
```

它们不代表 adjudicated truth，也不会自动产生 Evidence Admission 或 Canon mutation。

## 🔬 Current post-RC-9 evidence chain

```text
RC-9 lexical baseline
        ↓
Comparator v1
semantic recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
architecture reassessment
        ↓
RRTIC-v1
architecture contract only
```

Comparator classification：`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。  
NLI classification：`NLI_NEUTRAL_FILTER_GATE_FAILED`。

RRTIC-v1 是 typed suspicion/qualifier inspection contract，不提供 model、reranker、truth score、accept/reject policy、Evidence Admission、Contradiction Adjudication 或 Canon writer。

## 🛡 Authority firewall

```text
retrieval match != evidence
similarity != identity
repetition != corroboration
ranking != epistemic authority
candidate discovery != candidate adjudication
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

## 🏛 Authority roles

```text
Guardian      = structural integrity / structural policy boundary
TruthGate     = L3 admission authority
TrustSnapshot = deny-dominant reconciliation surface
CanonicalView = strict trusted read-time projection
TRACE         = provenance / replay evidence, not proof of truth
```

Discovery/inspection components 不能继承这些 authority roles。

## 💾 Storage truth

```text
SQLite ordinary local-first = ACTIVE
PostgreSQL/pgvector = INACTIVE
active=false
successful import != backend activation
physical L3 != strict Canon
```

PostgreSQL/pgvector 只是 inactive import/equivalence target，不代表 active Reader backend、automatic cutover、rollback 或 dual-write。

## 💶 Grant truth

NLnet NGI0 Commons Fund：**submitted / not selected / not awarded**。约 **€50,000** 是 planning context；**budget change: none**。

## 🌍 Localization state vocabulary

`CURRENT` = technical parity/freshness against the recorded source contract。  
`REFRESH_NEEDED` = translation remains useful but its Reader-dependent semantics lag the current source。  
这些状态都不等于 native-speaker editorial certification。

**历史里程碑状态（截至 2026-08-15；不是当前总体 inventory）：** Simplified Chinese 本页完成刷新后进入 `CURRENT`；仍需刷新的是 Arabic、Hindi、Japanese Reader-dependent root/detail surfaces。

当前整体翻译 freshness / inventory 请查阅[翻译状态台账](../TRANSLATION_STATUS.md)；上面的 scope 作为历史 checkpoint 保留。

## 🚫 Non-claims

本扩展参考不声称 semantic/hybrid/vector Reader runtime、NLI runtime filter、RRTIC runtime provider、active PostgreSQL/pgvector Reader selection、automatic proposition identity、automatic corroboration、universal truth、zero hallucinations 或 legal/security/GDPR certification。

英文 policy 主源：[`docs/EXTENDED_REFERENCE_POLICY.md`](../EXTENDED_REFERENCE_POLICY.md)。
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
