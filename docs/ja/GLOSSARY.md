<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-source: docs/GLOSSARY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- current-translation-source: docs/GLOSSARY.md@5903e90f3e0f2884f4ba257a71808d19fc439ebc -->
<!-- d4-locale: ja -->
<!-- d4-boundary: physical-l3-not-strict-canon -->
<!-- d4-boundary: retrieval-score-not-evidence -->
<!-- d4-boundary: model-output-not-source-truth -->
<!-- d4-boundary: migration-proof-not-claim-proof -->
<!-- d4-nonclaim: import-is-not-activation -->
<!-- d4-nonclaim: nlnet-not-awarded -->
<!-- d4-nonclaim: security-legal-gdpr-not-certified -->
<!-- d4-nonclaim: native-speaker-editorial-not-certified -->

> **post-#519 reconciliation:** 英語 source `main@b663aa8eeb78569337b2353f0462fe230ea913cf` に対する状態は **IN_PROGRESS / reviewer check pending**。継承した `CURRENT`/source hash marker は historical checkpoint provenance として保持し、native-speaker review は未実施です。

# 🇯🇵 Crystal 用語集

## 📖 Reader

**RC-1 / RC-2 / RC-3 / RC-4 / RC-5 / RC-6 / RC-7** — bounded implemented Reader layers。source-linked skeleton、structural map、multi-pass mechanics、proposition extraction、relation candidates、long-context working sets、cross-document candidate links を順に扱います。

**RC-9** — deterministic lexical **PRE-ADMISSION** candidate discovery。semantic Reader、Evidence Admission、Canon authority ではありません。

**dedicated Reader** — full/autonomous Reader core。現在 **not implemented**、`dedicated_reader_core=false`。

**EXTRACTED_PROPOSITION** — source-linked extracted candidate。`EXTRACTED_PROPOSITION != verified fact`。

**Reader candidate** — Reader が見つけた inspection candidate。`Reader candidate != admitted evidence`。

**contradiction candidate** — adjudication が必要な conflict candidate。`contradiction candidate != confirmed contradiction`。

## 🧬 RC-5 relation vocabulary

RC-5 は proposition presentation category と relation-candidate vocabulary を保持します。

- `POSSIBLE_CONTRADICTION`
- `EXCEPTION`
- `QUALIFICATION`
- `TENSION`

これらは presentation/inspection category であり automatic truth decision ではありません。

**source owner** — source identity / source record に対する provenance owner。truth oracle ではありません。

**proposition presentation category** — proposition/relation candidate の表示分類。Evidence や Canon relation を自動作成しません。

## 🔬 Post-RC-9 research

**Comparator v1** — frozen evaluation; classification `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。

**NLI neutral-filter v1** — frozen evaluation; classification `NLI_NEUTRAL_FILTER_GATE_FAILED`。`NLI label != proposition identity`。

**RRTIC-v1** — Reader Retrieval Typed Inspection Contract v1。architecture-only typed suspicion/qualifier contract。`RRTIC suspicion != adjudicated relation`、`rrtic_runtime_authorization=false`。

## 🏛 Authority / Canon

**Guardian** — structural integrity / structural policy boundary。truth oracle ではありません。

**TruthGate** — L3 admission authority。

**TrustSnapshot** — deny-dominant reconciliation surface。

**CanonicalView** — strict trusted read-time projection。

**physical L3** — physical multi-status graph/storage。`physical L3 != strict Canon`。

**strict Canon** — policy/authority が許可した trusted read projection。保存済みデータ全体と同義ではありません。

## 💾 Storage

**SQLite** — ordinary active local-first path。

**PostgreSQL/pgvector** — optional inactive import/equivalence target。`active=false`。successful import != backend activation。

## 🛡 Authority firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
```

## 💶 Grant

NLnet funding state: **submitted / not selected / not awarded**。約 **€50,000** は planning context only。**budget change: none**。`not awarded` を approved/funded と翻訳・再解釈してはいけません。

## 🧾 Certification boundary

`CURRENT` は recorded technical localization parity/freshness を意味します。native-speaker editorial certification、legal certification、GDPR certification、security certification を意味しません。

English terminology source: [`docs/GLOSSARY.md`](../GLOSSARY.md)。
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

> 詳細な post-#519 current boundary（schema v7、content-free lineage、bounded recovery）は [STATUS](./STATUS.md) と [STORAGE_AND_AUTHORITY_BOUNDARIES](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) を参照してください。

## post-V1 / #519 用語注記

**V1 COMPLETE** — V1 の bounded completion state。post-V1 governance #432 は CLOSED / COMPLETED ですが、V1.x/V2 や新しい runtime を自動的に開始しません。

**post-V1 Reader bridge** — #455/#457/#458 の bounded read-side / pre-admission component。semantic/model execution、Evidence Admission、Canon write、production authorization ではありません。

**confirmed single-source lineage** — authenticated curator が supported supersede path で exactly one source を明示確認した場合だけ記録される content-free lineage。通常の `SUPERSEDE` は causality の証明ではありません。

> 同期の基準は `main@b663aa8eeb78569337b2353f0462fe230ea913cf` で、PR #519 は merged、Issue #504 は CLOSED です。hosted main CI run `46235582855` は 9/9 SUCCESS の既存 evidence であり、この Draft のローカル実行ではありません。この文書更新は未 merge の documentation Draft PR で **IN_PROGRESS** です。
