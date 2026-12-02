<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

> **翻訳 reconciliation status:** `IN_PROGRESS / reviewer check pending`。英語 source は `main@b663aa8eeb78569337b2353f0462fe230ea913cf`。継承した `CURRENT`/hash marker は historical checkpoint provenance のみで、native-speaker review は未実施です。
> **現在のソース・チェックポイント（2026-11-30）：** PR #520 は `main@383926ec7981462e60bad62c8334f1d5a5ede4e0` にマージ済みです。最終 PR HEAD は `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741` です。マージ後のホスト CI [46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) は 9/9 `SUCCESS` でした。これは公開と CI の記録であり、編集レビューの完了を示すものではありません。10言語の編集レビューは `IN_PROGRESS` のままで、母語話者による校閲は未実施です。アラビア語の RTL/Bidi 表示確認は `NOT TESTED` です。
<!-- localization-source: main@6b45bdd196eb42dea7bc30f58d69799b4b1712f2 -->
<!-- localization-status: CURRENT -->
<!-- current-localization-source: main@5903e90f3e0f2884f4ba257a71808d19fc439ebc -->
<!-- current-english-readme-source: main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883 -->
# 🔱 Velantrim ExoCortex — Crystal

> 🌐 🇬🇧 [English](./README.md) · 🇩🇪 [Deutsch](./README.de.md) · 🇫🇷 [Français](./README.fr.md) · 🇪🇸 [Español](./README.es.md) · 🇮🇹 [Italiano](./README.it.md) · 🇷🇺 [Русский](./README.ru.md) · 🇨🇳 [简体中文](./README.zh-CN.md) · 🇸🇦 [العربية](./README.ar.md) · 🇯🇵 **日本語** · 🇮🇳 [हिन्दी](./README.hi.md)

## 💠 「見つかった」と「真である」を分離する local-first メモリ／evidence 基盤

Crystal は、過去の取り組みを生かせる AI パートナーとともに、人が自分のアイデアを発展させられるようにする、という広い目標から生まれました。Crystal が担うのは、そのための記憶の土台です。主張の出典と、何を信頼するかについての判断を確認できるようにします。

Crystal は、**監査可能な AI memory** のための local-first な研究・実装ラインです。Discovery、provenance、Evidence Admission、epistemic authority、trusted Canon、presentation を分離し、関連情報を検索できたこと自体が「真として認可された」ことにならないよう設計されています。

> 👤 **初めて Crystal を読む方:** まずこのページを読んでください。human-first の公開入口です。
>
> 🤖 **AI / agents / automated auditors:** **[Special for AI →](./docs/ai/README.md)** から開始してください。この README だけから live repository state を再構成しないでください。
>
> 📚 **より深いアーキテクチャ:** **[Deep System Overview →](./docs/OVERVIEW.md)** に進んでください。

`v0.3.0` · 🎯 **100% line-coverage gate** · 🧬 **Ring Zero mutation gate** · ✅ **9 permanent CI jobs** · 🐍 **standard-library-first default runtime** · ⚖️ **AGPL-3.0**

## 👋 Crystal は何を解決するのか

一般的な retrieval / RAG は「何が関連して見えるか」を得意とします。Crystal が追加で扱うのは、その後の境界です。

- 情報はどこから来たのか。
- 同じ proposition を支持しているのか、単に同じ話題なのか。
- admitted evidence として扱えるのか。
- contradiction は本当に adjudicate されたのか。
- trusted memory に入れてよいのは何か。
- grounded answer として提示してよいのは何か。

> **Discovery may propose what deserves inspection. Authority is a separate decision path.**

たとえば、アシスタントが「ある決定は承認済み」と書かれた古いメモを見つける場合があります。メモを見つけることは有用ですが、現在も有効な承認として扱うには、出典、文脈、記録された判断も確認する必要があります。

## 🧠 Mental model

```mermaid
mindmap
  root((💠 Crystal))
    🔎 Discovery
      Sources
      Reader
      Candidate retrieval
    🧾 Evidence
      Provenance
      Support
      Admission
    🛡 Authority
      Guardian
      TruthGate
    🏛 Canon
      Trusted local state
    💬 Presentation
      Grounded answer
      Bounded refusal
    🔬 Research
      Evaluation
      Falsification
      Architecture
```

この図は概念領域を示すもので、authority inheritance を示すものではありません。candidate discovery と epistemic authorization は意図的に別の経路です。

## ⚙️ Authority flow

```text
                 DISCOVERY SIDE                         AUTHORITY SIDE

📥 source → 📖 Reader → 🔎 candidates       │       🧾 evidence boundary
                                            │                ↓
              may surface                   │       🛡 Guardian → TruthGate
              may compare                   │                ↓
              may inspect                   │       TrustSnapshot → CanonicalView
                                            │                ↓
                                            │            🏛 strict Canon
                                            │                ↓
                                            │       💬 answer / refusal

                 proposal                    │          authorization
```

retrieval score、model label、typed suspicion は inspection を助けられますが、trusted state を変更する authority は持ちません。

## 🌳 System tree

```text
💠 Crystal
│
├── 📖 Reader
│   ├── RC-1…RC-7 bounded implemented layers
│   ├── RC-9 deterministic lexical PRE-ADMISSION candidate discovery
│   └── RRTIC-v1 typed inspection contract — architecture only
│
├── 🧾 Evidence & provenance
├── 🛡 Guardian / TruthGate
│
├── 🏛 Memory / Canon
│   ├── L0 — working cache
│   ├── L1 — operational SQLite
│   ├── L2 — pending / review
│   ├── L3 — physical multi-status graph
│   ├── TrustSnapshot — deny-dominant reconciliation
│   └── CanonicalView — strict trusted read projection
│
├── 💬 HTTP /ask · CLI ask · MCP search — read-only
├── 🧪 Evaluation
│   ├── RC-9 lexical baseline
│   ├── Comparator v1 — frozen gate FAIL
│   └── NLI neutral-filter v1 — frozen gate FAIL
├── 🤖 AI documentation interface
├── ⚙ Machine-readable implementation truth
└── 🔬 Evidence / history surfaces
```

`physical L3 != strict Canon`。物理的に保存されたことと、strict trusted read に認可されたことは同義ではありません。

## 🔄 Architecture topology

```mermaid
flowchart LR
    S["📥 Sources"] --> R["📖 Reader"]
    R --> D["🔎 Candidate discovery"]
    R --> P["🧾 Provenance"]
    D --> I["🧬 Typed inspection"]
    P --> E["🧾 Evidence boundary"]
    I --> E
    E --> G["🛡 Guardian / TruthGate"]
    G --> C["🏛 Canon"]
    C --> Q["💬 Grounded presentation"]
    X["🔬 Tests · evaluation · evidence"] -. constrain .-> D
    X -. constrain .-> G
```

## 📊 現在の capability reality-check

| Surface | Status | Current boundary |
|---|---|---|
| Reader RC-1…RC-7 | ✅ Implemented | bounded Reader layers |
| Reader RC-9 | ✅ Implemented | deterministic lexical **PRE-ADMISSION** discovery |
| Comparator v1 | 🧊 Frozen evaluation | semantic recall recovered; discrimination gate **FAIL** |
| NLI neutral-filter v1 | 🧊 Frozen evaluation | discrimination improved; recall-safety gate **FAIL** |
| RRTIC-v1 | 📐 Architecture contract | typed suspicion / qualifier inspection; no runtime provider |
| Guardian / TruthGate | ✅ Implemented | authority boundary; not retrieval ranking |
| TrustSnapshot / CanonicalView | ✅ Implemented | deny-dominant reconciliation / strict projection |
| SQLite | ✅ Active | ordinary local-first path |
| PostgreSQL/pgvector | ⛔ Inactive | import/equivalence target only; `active=false` |
| semantic/hybrid Reader runtime | ❌ Not authorized | no Reader FTS/ANN/vector runtime |
| NLI Reader runtime filter | ❌ Not authorized | failed evaluation only |
| RRTIC runtime provider | ❌ Not authorized | contract only |
| dedicated/full Reader | ❌ Not implemented | `dedicated_reader_core=false` |

## 📖 Reader progression

```text
RC-1  source-linked skeleton
  ↓
RC-2  version-bound structural map
  ↓
RC-3  deterministic bounded multi-pass mechanics
  ↓
RC-4  source-linked proposition extraction
  ↓
RC-5  typed relation candidates
  ↓
RC-6  bounded long-context working sets
  ↓
RC-7  explicit cross-document candidates
  ↓
RC-9  deterministic lexical PRE-ADMISSION candidate discovery
```

RC-1…RC-7 は bounded implemented Reader layers です。RC-9 は implemented deterministic lexical candidate discovery です。どちらも Evidence Admission や Canon authority ではありません。

## 🔬 Post-RC-9 research truth

```text
RC-9 lexical baseline
        ↓
Comparator v1
semantic recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
post-NLI architecture reassessment
relation-contract mismatch
        ↓
RRTIC-v1
architecture contract only
```

RC-9 retained classification: `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`。

Comparator v1 classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`。これは frozen evaluation evidence であり semantic Reader runtime の authorization ではありません。

NLI neutral-filter v1 classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`。discrimination は改善しましたが、frozen recall-safety gate を満たしませんでした。NLI runtime filter は authorized されていません。

RRTIC-v1 は Reader Retrieval Typed Inspection Contract v1 です。model、reranker、truth score、identity engine、Evidence Admission authority、contradiction adjudicator、Canon writer ではありません。

### RC-9 凍結対照の過去の指標

英語版 README に記録された RC-9 凍結対照の結果は、Recall@5 `0.937500`、Precision@5 `0.187500`、MRR `0.895833` です。分類は `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP` です。範囲を限定した合成検索ベンチマークの過去の結果であり、今回の文書レビューで新たに実行・計測したものではありません。また、意味的正確性、認識論的妥当性、実運用規模での品質を示す測定値ではありません。

## 🧬 RRTIC-v1

```text
relation families:
EQUIVALENCE_SUSPECT
RELATED_SUSPECT
CONTRADICTION_SUSPECT
QUALIFICATION_SUSPECT
TOPIC_ONLY_SUSPECT
UNKNOWN

qualifier states:
MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE
```

```text
identity_claimed=false
evidence_admitted=false
adjudication_performed=false
runtime_authorization=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
semantic_hybrid_reader_runtime=false
```

## 🛡 Authority Firewall

以下は architecture invariants です。

```text
coverage != comprehension proof
pass completion != comprehension proof
working-set coverage != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition != corroboration
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
NLI contradiction != contradiction adjudication
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
physical L3 != strict Canon
```

## 🧠 一般的なメモリ／検索方式と Crystal の違い

これはアーキテクチャ上の位置づけを示す表であり、性能ランキングではありません。異なるシステムが、同じ大きな課題の異なる層を担うことがあります。

| アプローチ | 主な重点 | Crystal が異なる点 |
|---|---|---|
| 📦 従来型のベクトル RAG (Classic vector RAG) | 生成のために関連コンテキストを検索する | 関連性は evidence、identity、Canon authority とは分離される |
| 🧠 エージェント・メモリシステム (agent memory systems) | agent/user に役立つ context を保持する | provenance、admission boundary、監査可能な trusted-state transition |
| 🕸 グラフ／時間的メモリシステム (graph / temporal-memory systems) | relationship と変化する context を表現する | 発見された関係は、明示的な authority 要件を満たすまで candidate のまま |
| 💠 Crystal | evidence-first の local memory と Reader boundary | local-first の信頼状態分離、deny-safe authority、research と runtime の明示的な区別 |

外部システムは進化します。日付と source link を伴う比較の背景は [Deep System Overview](./docs/OVERVIEW.md) にまとめています。この README は変化する第三者製品の仕様を恒久的なプロジェクト事実として扱いません。

Historical compatibility の executable literal も保持します。

```text
reader_core_rc1_skeleton               = true
reader_core_rc2_structural_map         = true
reader_core_rc3_multi_pass_mechanics   = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates    = true
reader_core_rc6_long_context_strategy  = true
reader_core_rc7_cross_document_links   = true
dedicated_reader_core                  = false
contradiction candidate  != confirmed contradiction
```

## 🏛 Memory / authority surfaces

| Surface | Role | Boundary |
|---|---|---|
| L0 | working cache | ephemeral |
| L1 | operational state | durable local state |
| L2 | pending / review | no automatic admission |
| physical L3 | multi-status graph | not strict Canon |
| Guardian | structural integrity / policy | not truth oracle |
| TruthGate | L3 admission authority | separate from retrieval |
| TrustSnapshot | reconciliation | deny-dominant |
| CanonicalView | trusted read projection | strict policy-allowed view |
| TRACE / Receipt | audit / replay | evidence of operation, not generator of truth |
| ContradictionReport | conflict object | no automatic winner |

## 💬 Read-only query boundary

```text
HTTP /ask
CLI ask
MCP search
     ↓
core.query_pipeline.query()
     ↓
strict read-only canonical projection
```

これらの public query surfaces は fact を作成せず、ESM を変更せず、L3 に書き込みません。Explicit ingest / review は独立した write path です。

## 💾 SQLite と PostgreSQL/pgvector

```text
SQLite
└── ordinary active local-first runtime
    ├── reads / writes
    ├── backup / restore
    └── bounded logical export

PostgreSQL 16 + pgvector
└── optional inactive import/equivalence target
    ├── explicit optional dependency
    ├── SERIALIZABLE import
    ├── exact target re-hash
    └── active=false
```

successful import != backend activation。Import success は runtime selection、Reader activation、automatic switching、cutover、rollback、dual-write、ANN acceptance、TruthGate admission を意味しません。

## ⚖️ Contradiction decisions

```text
unresolved contradiction
        ↓
ContradictionReport
        ↓
scoped curator + capability + lease
        ↓
COEXIST / CONTEXTUALIZE / SUPERSEDE
        ↓
audited canonical write path
```

candidate / suspicion 自体はこの決定を代替しません。

## 💶 Grant truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

Historical/public compatibility literal: `submitted / under review / not awarded`。

約 **€50,000** は planning / transparency context にすぎません。approved budget、award、payment commitment ではありません。failed evaluation を grant narrative によって runtime capability に変換することもありません。

## 📎 Historical runtime evidence

以下は current repository test count ではなく、retained verified runtime checkpoint の compatibility evidence です。

```text
Verified runtime checkpoint:
bbd816c09dd39a02e6de6c1014438490572f40f6

Historical tests:
2078 passed / 13 skipped / 0 failed

Historical measured coverage:
9756 statements / 100.00% line coverage
```

現在の live CI / repository lifecycle は GitHub から解決してください。historical numbers を current と誤読しないでください。

## 🚀 Quick start

```bash
git clone https://github.com/velantrian/velantrim-exocortex-crystal.git
cd velantrim-exocortex-crystal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
```

Optional PostgreSQL dependency: `pip install -e '.[postgresql]'`。これは backend activation ではありません。

## 🚫 Non-claims

Crystal は次を主張しません。

- universal truth / zero hallucinations;
- automatic proposition identity;
- automatic corroboration;
- semantic/hybrid/vector Reader runtime authorization;
- NLI Reader runtime filter authorization;
- RRTIC runtime provider authorization;
- active PostgreSQL/pgvector Reader backend;
- automatic storage cutover / rollback / dual-write;
- native-speaker editorial certification;
- legal / security / GDPR certification;
- NLnet award or committed funding.

## 🧭 ドキュメント案内

### 👤 人向け概要

- [Deep System Overview](./docs/OVERVIEW.md)
- [Architecture overview](./docs/ARCHITECTURE_OVERVIEW.md) · [Full architecture](./docs/ARCHITECTURE.md)
- [Documentation map](./docs/DOCUMENTATION_MAP.md)

### 🤖 AI・エージェント・自動監査向け

- [Special for AI](./docs/ai/README.md)
- [Implementation manifest](./docs/status/implementation-manifest.json)
- [Current status](./docs/STATUS.md) · [Implementation status](./docs/IMPLEMENTATION_STATUS.md)

### 🔬 検証・デューデリジェンス

- [TEST_REPORT](./TEST_REPORT.md) · [Reviewer Guide](./docs/REVIEWER_GUIDE.md)
- `eval/**`, architecture contracts, and exact GitHub commit / CI evidence

### 🌍 ローカライズ・貢献・ガバナンス

- [Localization policy](./docs/LOCALIZATION_POLICY.md) · [Translation status](./docs/TRANSLATION_STATUS.md)
- [Roadmap](./ROADMAP.md)
- [Contributing](./CONTRIBUTING.md) · [Security](./SECURITY.md) · [Governance](./GOVERNANCE.md)
- [AGPL-3.0 License](./LICENSE)

> 英語版が primary/source language です。Japanese `CURRENT` は recorded technical parity を意味し、native-speaker editorial certification を意味しません。

### 🇯🇵 日本語 D1–D5 文書
- [日本語文書の入口（README）](./docs/ja/README.md)
- [クイックスタート（Quickstart）](./docs/ja/QUICKSTART.md)
- [状態（Status）](./docs/ja/STATUS.md)
- [実装状況（Implementation Status）](./docs/ja/IMPLEMENTATION_STATUS.md)
- [アーキテクチャ概要（Architecture Overview）](./docs/ja/ARCHITECTURE_OVERVIEW.md)
- [安全性・プライバシー・障害（Safety, Privacy and Failures）](./docs/ja/SAFETY_PRIVACY_AND_FAILURES.md)
- [ストレージと権限の境界（Storage and Authority Boundaries）](./docs/ja/STORAGE_AND_AUTHORITY_BOUNDARIES.md)
- [レビュアーガイド（Reviewer Guide）](./docs/ja/REVIEWER_GUIDE.md)
- [助成金の概要（Grant Overview）](./docs/ja/GRANT_OVERVIEW.md)
- [用語集（Glossary）](./docs/ja/GLOSSARY.md)
- [拡張リファレンス（Extended Reference Guide）](./docs/ja/EXTENDED_REFERENCE_GUIDE.md)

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


## Historical post-#519 reconciliation status

PR #519 は merged、Issue #504 は closed という英語 source の current fact を反映済みです。文書全体の日本語 parity は現在 **IN_PROGRESS / reviewer check pending** で、継承 `CURRENT`/hash marker は historical provenance です。英語 source の bounded current boundary は SQLite schema v7、content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` と `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`、authenticated curator による exactly-one-source supersede path に限定されます。multi-source/全 producer coverage、global-copy deletion、distributed atomicity/exactly-once、automatic re-formation/re-ingest、GDPR/legal compliance は主張しません。Arabic RTL render は実行していません。

## Historical post-V1 / #519 同期注記

V1 は **COMPLETE / 100% / FREEZE-STABILITY** で、post-V1 governance #432 は CLOSED / COMPLETED です。post-V1 の Reader Product Bridge v0.1、local UTF-8 text/Markdown source v0.1、local PDF source v0.1（#455、#457、#458）は bounded read-side / pre-admission components であり、semantic/model execution、Evidence Admission、Canon write、production authorization ではありません。PR #464 / Issue #463 の public-read evidence-standing hardening も read-authority 条件であり、新しい admission ではありません。

`main@b663aa8eeb78569337b2353f0462fe230ea913cf`、PR #519 merged、Issue #504 CLOSED、hosted CI run `46235582855` の 9/9 SUCCESS は既存の main evidence です。この日本語更新の編集レビューは **IN_PROGRESS** で、native-speaker review と Arabic RTL rendering は実施していません。
