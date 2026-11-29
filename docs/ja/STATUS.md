<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-source: docs/STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/STATUS.md@5903e90f3e0f2884f4ba257a71808d19fc439ebc -->
<!-- truthgate-v1-source: docs/STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: ja -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->

> **post-#519 reconciliation:** 英語 source `main@b663aa8eeb78569337b2353f0462fe230ea913cf` に対する状態は **IN_PROGRESS / reviewer check pending**。継承した `CURRENT`/source hash marker は historical checkpoint provenance として保持し、native-speaker review は未実施です。

# 🇯🇵 Crystal — 現在の状態

**状態日:** 2026-08-15  
**Frozen Reader architecture checkpoint:** `76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` — Reader Retrieval Typed Inspection Contract v1 / PR #392  
**RRTIC exact-head CI:** `31754798549` — 9/9 SUCCESS  
**RRTIC post-merge CI:** `31771677028` — 9/9 SUCCESS  
**Japanese parity audit base:** `main@5903e90f3e0f2884f4ba257a71808d19fc439ebc`

## TruthGate v1 — PR #440 後の再確認

この D1 ページは、`main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a` における英語ポリシーの実質的な変更に対して再確認済みです。`WORLD_FACT` のデフォルト TruthGate ポリシーは固定かつバージョン管理され、`DEFAULT_MIN_CONFIDENCE = 0.05`、`TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"` です。process-local adaptation は telemetry/research のままであり、デフォルトの admission authority を暗黙に変更しません。この明確化は Reader/RAG/retrieval runtime や PostgreSQL/pgvector を有効化せず、Canon を拡張せず、Titan へ authority を移譲しません。以前の source marker は historical provenance として保持されます。

> 📎 次の runtime 数値は retained historical compatibility evidence であり、現在の repository test count ではありません。

```text
bbd816c09dd39a02e6de6c1014438490572f40f6
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
```

## 📖 Current Reader position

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

RC-1…RC-7 は bounded implemented Reader layers。RC-9 は implemented deterministic lexical **PRE-ADMISSION** candidate discovery です。Comparator v1 と NLI neutral-filter v1 は frozen evaluation evidence で、どちらも gate FAIL。RRTIC-v1 は frozen typed-inspection architecture contract であり runtime provider はありません。

## 🔬 Evidence chain

```text
RC-9 lexical discovery
        ↓
Evaluation Surface v2
        ↓
Comparator v1
recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
post-NLI reassessment
relation-contract mismatch
        ↓
RRTIC-v1
architecture contract only
```

Retained RC-9 control K=5: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard-negative hits `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`。

Comparator classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。  
NLI classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`。

## 🧬 RRTIC-v1

RRTIC-v1 は suspicion-only relation families `EQUIVALENCE_SUSPECT`, `RELATED_SUSPECT`, `CONTRADICTION_SUSPECT`, `QUALIFICATION_SUSPECT`, `TOPIC_ONLY_SUSPECT`, `UNKNOWN` と qualifier states `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE` を定義します。

model execution、filtering、reranking、identity decision、evidence admission、contradiction adjudication、Canon mutation は行いません。

## 🛡 Authority boundaries

```text
coverage != comprehension proof
pass completion != comprehension proof
working-set coverage != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
```

Guardian、TruthGate、TrustSnapshot、CanonicalView は独立した authority/read roles を維持します。Public `HTTP /ask`, `CLI ask`, `MCP search` は read-only です。

## 💾 Storage / grant / localization

SQLite は ordinary active local-first path。PostgreSQL/pgvector は inactive target で `active=false`。automatic backend switching はありません。`physical L3 != strict Canon` であり successful import も backend activation ではありません。

NLnet は **submitted / not selected / not awarded**。約 €50,000 は planning context only、budget change: none。

Current Japanese parity audit base は `main@5903e90f3e0f2884f4ba257a71808d19fc439ebc`。旧 source marker `a497b7d3cfbe59ca75b11d7449d5a728455b3130` は historical provenance のみです。Live repository lifecycle state は GitHub から解決してください。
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

## post-#519 bounded lineage and erasure boundary

英語 source の current framing: SQLite schema **v7**。`fact_lineage(derived_fact_id, source_fact_id, created_at)` と `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` は content-free です。lineage は authenticated curator の supersede path で、**明示的にちょうど1つの source を確認した場合だけ**作成されます。通常の conflict `SUPERSEDE` は causality の証明ではありません。producer path 全体の完全性は未証明で、multi-source lineage は未対応です。

bounded cascade continuation/recovery は durable L1 lineage と captured legacy L3-only target IDs を使いますが、recovery は new admission ではありません。physical L3 projection は別個の retryable operation であり distributed transaction ではありません。PR #518 は `erasure_cascade_targets(parent_id, derived_id)` という互換しない same-name schema の別 Draft で、reviewed migration/unification なしに統合しません。global-copy deletion、distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance、full producer coverage は主張しません。

`retrieval != evidence`、`evidence != truth`、`physical L3 != strict Canon`、`implemented != activated`、`tested != authorized`、`lineage != admission`、`recovery != new admission` を維持します。歴史的 discrepancy `142 passed + 3 scenario failures` は **UNRESOLVED** のままで、新しいテストではありません。exact-main hosted CI `46235582855` の 9/9 SUCCESS は既存 evidence のみで、この reconciliation は runtime tests を実行していません。

## post-V1 / #519 同期注記

V1 は **COMPLETE / 100% / FREEZE-STABILITY**、P0/P1 は `0 / 0`、post-V1 governance #432 は CLOSED / COMPLETED です。post-V1 の Reader Product Bridge v0.1、local UTF-8 text/Markdown source v0.1、local PDF source v0.1（#455、#457、#458）は bounded read-side / pre-admission components です。#464 / Issue #463 の exact `TrustSnapshot`-resolved claim に対する replayable evidence 条件は read-authority hardening であり、新しい admission ではありません。

PR #519 merged、Issue #504 CLOSED、exact-main hosted CI `46235582855` は 9/9 SUCCESS ですが、このローカル文書作業の test run ではありません。documentation Draft PR は未 merge の **IN_PROGRESS** で、native-speaker review は未実施です。
