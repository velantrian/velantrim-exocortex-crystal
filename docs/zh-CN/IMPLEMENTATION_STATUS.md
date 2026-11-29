<!-- translation-source: docs/IMPLEMENTATION_STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/IMPLEMENTATION_STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/IMPLEMENTATION_STATUS.md@5e6301f0eaee1a6c85d8543be89dc2e606dc05a8 -->
<!-- truthgate-v1-source: docs/IMPLEMENTATION_STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: zh-CN -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
# 🇨🇳 实现状态：Crystal 当前能力与明确未实现项

## TruthGate v1 — PR #440 后的实现对齐

本 D1 页面已针对 `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a` 中英文政策的实质性变化重新核对。默认 `WORLD_FACT` admission 使用固定且版本化的 policy：`DEFAULT_MIN_CONFIDENCE = 0.05`，`TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`。process-local adaptation 仍属于 telemetry/research，不会改变 default admission threshold。显式 `min_confidence` 仍是现有 internal/test flows 的 bounded caller parameter。此变化不会增加 Reader/RAG/retrieval runtime，不会启用 PostgreSQL/pgvector，不扩展 Canon，也不会向 Titan 转移 authority。此前的 source markers 保留为 historical provenance。

## ✅ Reader implementation boundary

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
reader_core_rc6_long_context_strategy = true
reader_core_rc7_cross_document_links = true
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core = false
semantic_hybrid_reader_runtime = false
rrtic_runtime_authorization = false
nli_reader_runtime_filter = false
```

| Component | 状态 | 当前边界 |
|---|---|---|
| Reader RC-1…RC-7 | ✅ Implemented | bounded Reader layers，不产生自动 epistemic authority |
| Reader RC-9 | ✅ Implemented | deterministic lexical PRE-ADMISSION candidate discovery |
| Comparator v1 | 🧊 Frozen evaluation | semantic recall recovered；discrimination gate FAIL |
| NLI neutral-filter v1 | 🧊 Frozen evaluation | discrimination improved；recall-safety gate FAIL |
| RRTIC-v1 | 📐 Frozen architecture contract | typed suspicion/qualifiers；没有 runtime provider |
| Guardian / TruthGate | ✅ Implemented | authority boundary，不是 retrieval component |
| TrustSnapshot / CanonicalView | ✅ Implemented | deny-dominant reconciliation / strict trusted projection |
| SQLite ordinary runtime | ✅ Active | local-first ordinary path |
| PostgreSQL/pgvector import target | ⛔ Inactive | `active=false`，不进入 normal runtime composition |
| semantic/hybrid Reader runtime | ❌ Not authorized | 无 Reader FTS/ANN/vector backend |
| RRTIC runtime provider | ❌ NOT AUTHORIZED / NOT IMPLEMENTED | architecture contract only |
| NLI Reader runtime filter | ❌ NOT AUTHORIZED / NOT IMPLEMENTED | frozen failed evaluation only |
| dedicated/full autonomous Reader | ❌ Not implemented | bounded layers ≠ autonomous Reader core |

## 🛡 Authority invariants

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

RC-1…RC-7 与 RC-9 的实现不能绕过 Guardian / TruthGate，也不能因为 retrieval、ranking、NLI label 或 typed suspicion 而自动创建 strict Canon authority。

## 🧬 RRTIC-v1 implementation status

RRTIC-v1 只冻结 relation suspicion 与 structural qualifier vocabulary。它没有 model execution、hard filter、reranking、identity claim、evidence admission、adjudication、truth score、accept/reject policy 或 Canon writer。

因此：

```text
RRTIC contract implemented as architecture documentation = yes
RRTIC runtime provider = NOT AUTHORIZED / NOT IMPLEMENTED
rrtic_runtime_authorization = false
```

## 💾 Storage

```text
SQLite ordinary local-first = ACTIVE
PostgreSQL/pgvector = INACTIVE
active=false
successful import != backend activation
physical L3 != strict Canon
```

可选 PostgreSQL/pgvector surface 只覆盖 inactive import/equivalence path。没有 automatic switching、cutover、rollback、dual-write 或 Reader backend activation。

## 💶 Grant truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

约 €50,000 只是 planning/transparency context，不是 approved budget 或 committed funding。

## 📎 Historical evidence

`bbd816c09dd39a02e6de6c1014438490572f40f6`、`2078 passed / 13 skipped / 0 failed` 与 `9756 statements / 100.00% line coverage` 保留为 historical compatibility evidence；它们不是当前 repository test count。

精确 live implementation 与 CI 状态必须从 GitHub、[`docs/STATUS.md`](../STATUS.md)、[`TEST_REPORT.md`](../../TEST_REPORT.md) 与 [machine-readable manifest](../status/implementation-manifest.json) 解析。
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

## V1 与 post-V1 bounded surfaces

Merged implementation 的 V1 状态是 **COMPLETE / 100% / FREEZE-STABILITY**，P0/P1 为 `0 / 0`；Issue `#432` 已 **CLOSED / COMPLETED**，不会自动产生 V1.x、V2 或 research runtime。以下 post-V1 surfaces 是 bounded read-side/pre-admission 组件，不是 semantic/model runtime，也不获 production authorization：

| Capability | 状态 | 主要边界 |
|---|---|---|
| Reader Product Bridge v0.1 | **IMPLEMENTED / POST-V1 / NOT PRODUCTION-AUTHORIZED** | caller-bounded inspection before admission |
| Local file Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | local UTF-8 source bridge |
| Local PDF Reader source v0.1 | **IMPLEMENTED / POST-V1 / PRE-ADMISSION** | local PDF source bridge |
| Public current-evidence standing / exact resolved-claim binding | **IMPLEMENTED** | current evidence required for public grounding |
| Dedicated/full autonomous Reader | **NOT IMPLEMENTED** | `dedicated_reader_core=false` |
| Reader FTS / ANN / vector DB | **NOT AUTHORIZED / NOT IMPLEMENTED** | no Reader vector backend |
| NLI filter / CrossEncoder reranker | **NOT AUTHORIZED / NOT IMPLEMENTED** | frozen failed evaluation only |

## Public evidence-standing invariant

PR #464 / Issue #463 只加强 read authority：resolved `VERIFIED` fact 必须仍有 qualifying replayable evidence，且该 evidence 必须绑定到 exact `TrustSnapshot`-resolved claim。它不扩展 Canon authority、不改写历史 ESM/Receipt、不削弱 TruthGate/Guardian/WriteGate，也不授权 production runtime。

```text
same fact_id != same claim
evidence(C1) != evidence(C2)
historical VERIFIED != current evidence-backed standing
support loss != falsity
receipt authenticity != current standing
```

## 持久化与 recovery 边界

SQLite 仍是 ordinary active local-first profile；backup/verify/inactive restore、bounded logical export 与显式 outbox recovery 不等于 distributed sync 或 exactly-once。PostgreSQL/pgvector 仍为 inactive import/equivalence target，不能推出 activation、cutover、dual-write、Reader backend selection 或 production readiness。
## 🔄 Post-519 当前状态（文档 reconciliation）
当前源代码基线为 `main@b663aa8eeb78569337b2353f0462fe230ea913cf`：PR #519 已合并，Issue #504 已关闭。简体中文文档 reconciliation 仍在独立的未合并 Draft PR 中，状态为 **IN_PROGRESS / reviewer check pending**；这不是 runtime、schema 或 authority 变更。旧的 `CURRENT`、source/hash 与 translation-status markers 仅作为 historical checkpoint provenance 保留。

SQLite schema v7 使用不含内容的 `fact_lineage(derived_fact_id, source_fact_id, created_at)` 与 `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`。lineage 只在 authenticated curator 的 supersede path、并且明确确认恰好一个 source 时创建；ordinary conflict `SUPERSEDE` 不证明 causality。producer paths 的完整覆盖尚未证明，multi-source lineage 不支持。bounded cascade continuation/recovery 使用 durable L1 lineage 以及 captured legacy L3-only target IDs；recovery 不是 new admission。物理 L3 projection 是独立的、可重试的 store operation，不是 distributed transaction。

本边界不声称删除 backups、exports、remote/provider copies 或 independent stores；不声称 distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance 或完整 producer coverage。PR #518 是另一个带冲突 Draft，其同名表为 `erasure_cascade_targets(parent_id, derived_id)`；未经 reviewed migration/unification 不得合并。历史 discrepancy `142 passed + 3 scenario failures` 仍为 **UNRESOLVED**，不是新测试；exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) 是既有 hosted evidence，9/9 SUCCESS，不是本次本地运行。

边界仍然是：`retrieval != evidence`；`evidence != truth`；`physical L3 != strict Canon`；`implemented != activated`；`tested != authorized`；`lineage != admission`；`recovery != new admission`。本地化 native-speaker review 未执行；Arabic RTL render 也未执行。
