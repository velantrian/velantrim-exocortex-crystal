<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-source: docs/ARCHITECTURE_OVERVIEW.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/ARCHITECTURE_OVERVIEW.md@208f1c772ee3a112cb803d2413c120bef23adb05 -->
<!-- current-translation-source: docs/ARCHITECTURE_OVERVIEW.md@5903e90f3e0f2884f4ba257a71808d19fc439ebc -->
<!-- d3-locale: ja -->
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

> **post-#519 reconciliation:** 英語 source `main@b663aa8eeb78569337b2353f0462fe230ea913cf` に対する状態は **IN_PROGRESS / reviewer check pending**。継承した `CURRENT`/source hash marker は historical checkpoint provenance として保持し、native-speaker review は未実施です。

# 🇯🇵 Crystal アーキテクチャ概要

## 🧠 中核原則

Crystal は **Discovery、Evidence、Authority、Canon、Presentation** を分離します。Reader が candidate を生成しても、retrieval、similarity、ranking、typed inspection によって truth authority を獲得することはありません。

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

- **RC-1** — source-linked Reader skeleton;
- **RC-2** — version-bound Structural Document Map;
- **RC-3** — bounded multi-pass mechanics;
- **RC-4** — source-linked proposition extraction;
- **RC-5** — typed relation candidates;
- **RC-6** — bounded long-context working-set strategy;
- **RC-7** — explicit cross-document candidates;
- **RC-9** — deterministic lexical **PRE-ADMISSION** candidate discovery.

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

RC-7 は automatic semantic matching を提供しません。RC-9 も Evidence Admission、identity engine、Canon authority ではありません。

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

Comparator classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。  
NLI classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`。

RRTIC-v1 は model-free typed inspection contract です。runtime model、reranker、NLI engine、semantic retrieval engine、proposition identity engine、Evidence Admission authority、adjudicator、Canon writer ではありません。

## 🛡 Authority roles

```text
Guardian      = structural integrity / structural policy boundary
TruthGate     = L3 admission authority
TrustSnapshot = deny-dominant reconciliation surface
CanonicalView = strict trusted read-time projection
TRACE         = provenance / replay evidence, not proof of truth
```

Guardian は truth oracle ではありません。`physical L3 != strict Canon`。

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

Public query は facts を作成せず、ESM を変更せず、L3 に書き込みません。Explicit ingest/review は独立した write path です。

## 💾 Storage

```text
SQLite ordinary local-first = ACTIVE
PostgreSQL/pgvector import/equivalence target = INACTIVE
active=false
successful import != backend activation
```

PostgreSQL/pgvector surface は automatic backend switching、Reader activation、ANN acceptance、cutover、rollback、dual-write を提供しません。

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

NLnet NGI0 Commons Fund: **submitted / not selected / not awarded**。約 €50,000 は planning context であり approved funding ではありません。

英語の詳細 architecture contract: [`docs/ARCHITECTURE.md`](../ARCHITECTURE.md)。日本語の storage/authority 境界: [`STORAGE_AND_AUTHORITY_BOUNDARIES.md`](./STORAGE_AND_AUTHORITY_BOUNDARIES.md)。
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

V1 は **COMPLETE / 100% / FREEZE-STABILITY**、post-V1 governance #432 は CLOSED / COMPLETED です。Reader Product Bridge v0.1 と local UTF-8 text/Markdown・PDF source v0.1（#455、#457、#458）は bounded read-side / pre-admission components で、semantic/model execution、Evidence Admission、Canon writes、production use を認可しません。#464 の public factual grounding 条件は exact `TrustSnapshot`-resolved claim に結び付く replayable evidence の read-authority 条件です。

#519 の schema v7 / content-free lineage / bounded cascade recovery はこの architecture boundary を変えません。同期は未 merge の documentation Draft PR で **IN_PROGRESS**、native-speaker review 未実施です。

> 同期の基準は `main@b663aa8eeb78569337b2353f0462fe230ea913cf` で、PR #519 は merged、Issue #504 は CLOSED です。hosted main CI run `46235582855` は 9/9 SUCCESS の既存 evidence であり、この Draft のローカル実行ではありません。この文書更新は未 merge の documentation Draft PR で **IN_PROGRESS** です。
