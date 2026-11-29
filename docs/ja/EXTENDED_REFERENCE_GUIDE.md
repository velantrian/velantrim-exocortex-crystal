<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-source: docs/EXTENDED_REFERENCE_POLICY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- current-translation-source: docs/EXTENDED_REFERENCE_POLICY.md@5903e90f3e0f2884f4ba257a71808d19fc439ebc -->
<!-- d5-locale: ja -->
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

> **post-#519 reconciliation:** 英語 source `main@b663aa8eeb78569337b2353f0462fe230ea913cf` に対する状態は **IN_PROGRESS / reviewer check pending**。継承した `CURRENT`/source hash marker は historical checkpoint provenance として保持し、native-speaker review は未実施です。

# 🇯🇵 Crystal Extended Reference Guide

このページは日本語の extended reference surface です。historical RC-5 compatibility vocabulary を保持しながら、現在の post-RC-9 / post-NLI / RRTIC-v1 architecture truth を明示します。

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

RC-1…RC-7 と RC-9 は bounded implemented components/layers。`dedicated_reader_core=false`。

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

次の presentation/inspection categories は compatibility vocabulary として保持されます。

```text
POSSIBLE_CONTRADICTION
EXCEPTION
QUALIFICATION
TENSION
```

adjudicated truth を意味せず、Evidence Admission や Canon mutation を自動生成しません。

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

Comparator classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。  
NLI classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`。

RRTIC-v1 は typed suspicion/qualifier inspection contract。model、reranker、truth score、accept/reject policy、Evidence Admission、Contradiction Adjudication、Canon writer は提供しません。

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

Discovery/inspection components はこれらの authority roles を継承しません。

## 💾 Storage truth

```text
SQLite ordinary local-first = ACTIVE
PostgreSQL/pgvector = INACTIVE
active=false
successful import != backend activation
physical L3 != strict Canon
```

PostgreSQL/pgvector は inactive import/equivalence target であり、active Reader backend、automatic cutover、rollback、dual-write を意味しません。

## 💶 Grant truth

NLnet NGI0 Commons Fund: **submitted / not selected / not awarded**。約 **€50,000** は planning context。**budget change: none**。

## 🌍 Localization state vocabulary

`CURRENT` = recorded source contract に対する technical parity/freshness。  
`REFRESH_NEEDED` = translation 自体は有用だが Reader-dependent semantics が現在の source に遅れている状態。  
どちらも native-speaker editorial certification ではありません。

**2026-08-15 時点の歴史的な Japanese refresh 状態（現在の全体 inventory ではありません）:** Japanese はこの refresh 後 `CURRENT`。残る Reader-dependent root/detail refresh backlog は Arabic と Hindi です。

現在の翻訳 freshness / inventory は [Translation Status Ledger](../TRANSLATION_STATUS.md) を参照してください。上の scope は当時の checkpoint として保持しています。

## 🚫 Non-claims

この extended reference は semantic/hybrid/vector Reader runtime、NLI runtime filter、RRTIC runtime provider、active PostgreSQL/pgvector Reader selection、automatic proposition identity、automatic corroboration、universal truth、zero hallucinations、legal/security/GDPR certification を主張しません。

English policy source: [`docs/EXTENDED_REFERENCE_POLICY.md`](../EXTENDED_REFERENCE_POLICY.md)。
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

V1 は **COMPLETE / 100% / FREEZE-STABILITY** です。post-V1 の #455/#457/#458 Reader bridges は bounded pre-admission read-side components であり、#464 の exact resolved-claim evidence-standing は read-authority hardening です。いずれも semantic runtime、Evidence Admission、Canon mutation、production authorization を追加しません。

#519 の schema v7、content-free lineage、bounded cascade recovery はこの reference の current boundary です。更新は未 merge の documentation Draft PR で **IN_PROGRESS**、native-speaker review は未実施です。

> 同期の基準は `main@b663aa8eeb78569337b2353f0462fe230ea913cf` で、PR #519 は merged、Issue #504 は CLOSED です。hosted main CI run `46235582855` は 9/9 SUCCESS の既存 evidence であり、この Draft のローカル実行ではありません。この文書更新は未 merge の documentation Draft PR で **IN_PROGRESS** です。
