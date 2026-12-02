## Historical post-#519 reconciliation — 2026-11-29 checkpoint; IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

# 🔱 Velantrim ExoCortex — Crystal

> 🌐 🇬🇧 [English](./README.md) · 🇩🇪 [Deutsch](./README.de.md) · 🇫🇷 [Français](./README.fr.md) · 🇪🇸 [Español](./README.es.md) · 🇮🇹 [Italiano](./README.it.md) · 🇷🇺 [Русский](./README.ru.md) · 🇨🇳 [简体中文](./README.zh-CN.md) · 🇸🇦 [العربية](./README.ar.md) · 🇯🇵 [日本語](./README.ja.md) · 🇮🇳 **हिन्दी**

<!-- localization-source: main@6b45bdd196eb42dea7bc30f58d69799b4b1712f2 -->
<!-- localization-status: CURRENT -->
<!-- current-localization-source: main@e1df11219ee4fc3b9c175b05c7569e568cf6f512 -->

## 💠 ऐसी AI memory जिसमें retrieval और truth अलग रहते हैं

Crystal एक व्यापक उद्देश्य से निकला है: लोगों को ऐसे AI साथी के साथ अपने विचार विकसित करने में मदद करना, जो पिछले काम का सहारा ले सके। Crystal का ध्यान उस स्मृति की नींव पर है: दावों के स्रोत और उन पर भरोसा करने के निर्णय जाँच के लिए स्पष्ट रखना।

Crystal एक **local-first, auditable AI memory/evidence infrastructure** है। इसका मूल नियम जानबूझकर conservative है: कोई relevant item मिल जाना उसे evidence, verified fact या Canon authority नहीं बनाता।

> 👤 **पहली बार Crystal पढ़ रहे हैं?** इस page से शुरू करें — यह human-first entry point है।
>
> 🤖 **AI / agents / automated reviewers:** **[Special for AI →](./docs/ai/README.md)** से शुरू करें; narrative README से machine state reconstruct न करें।
>
> 📚 **गहरी architecture view:** **[Deep System Overview →](./docs/OVERVIEW.md)**।

`v0.3.0` · 🎯 **100% line-coverage gate** · 🧬 **Ring Zero mutation gate** · ✅ **9 permanent CI jobs** · 🐍 standard-library-first default runtime · ⚖️ **AGPL-3.0**

किसी conflict में English primary source है। Localization policy: [docs/LOCALIZATION_POLICY.md](./docs/LOCALIZATION_POLICY.md). Current freshness ledger: [docs/TRANSLATION_STATUS.md](./docs/TRANSLATION_STATUS.md).

---

## 👋 Crystal क्या करता है?

Traditional RAG अक्सर पूछता है: “इस query से सबसे relevant text क्या है?” Crystal उसके बाद वाले प्रश्नों को formal बनाता है:

- यह जानकारी कहाँ से आई?
- क्या यह उसी proposition को support करती है या केवल related topic है?
- क्या यह केवल candidate है या evidence admission तक पहुँची?
- क्या contradiction वास्तव में adjudicate हुआ?
- क्या policy इसे trusted memory में आने देती है?
- grounded answer में क्या safely दिखाया जा सकता है?

Central boundary:

> **candidate discovery निरीक्षण के लिए items सुझा सकता है; candidate adjudication और authority path अलग रहते हैं।**

```text
fluent claim                  != trusted fact
retrieval match               != evidence
similarity                    != identity
ranking                       != epistemic authority
repetition                    != corroboration
candidate discovery           != candidate adjudication
Reader candidate              != admitted evidence
relation candidate            != admitted evidence
contradiction candidate       != confirmed contradiction
cross-document link           != Canon relation
NLI label                     != proposition identity
RRTIC suspicion               != adjudicated relation
evaluation pass               != runtime authorization
physical L3                   != strict Canon
```

Historical compatibility literal retained exactly:

```text
contradiction candidate  != confirmed contradiction
```

उदाहरण के लिए, सहायक को कोई पुरानी टिप्पणी मिल सकती है जिसमें किसी निर्णय को मंजूरी मिलने की बात हो। टिप्पणी मिलना उपयोगी है; उसे अब भी लागू मंजूरी मानने से पहले उसका स्रोत, संदर्भ और दर्ज निर्णय भी जाँचना ज़रूरी है।

## 🧠 Mental model

```text
💠 Crystal
├── 📥 Sources / explicit ingest
├── 📖 Reader RC-1 … RC-7
│   ├── provenance + structure
│   ├── bounded multi-pass mechanics
│   ├── source-linked propositions
│   ├── relation candidates
│   ├── long-context working sets
│   └── cross-document candidate links
├── 🔎 RC-9 lexical PRE-ADMISSION discovery
├── 🧪 frozen semantic-comparator / NLI evaluation evidence
├── 🧩 RRTIC-v1 typed inspection contract
├── 🛡️ Guardian → TruthGate
├── 🏛️ L0 / L1 / L2 / physical L3
├── 🔐 TrustSnapshot → CanonicalView
└── 🧾 TRACE / Receipt
```

## 🏗️ Data path और authority path

```text
Source / document
      ↓
Reader RC-1 … RC-7 bounded artifacts
      ↓
RC-9 lexical candidate discovery
      ↓
RRTIC suspicion / typed inspection
      ↓
inspection candidate
      ║
      ║  automatic authority नहीं
      ▼
explicit evidence / review path
      ↓
Guardian → TruthGate
      ↓
physical L3
      ↓
TrustSnapshot → CanonicalView STRICT
      ↓
grounded output / bounded refusal
```

Discovery ≠ Authority.

## 📖 Reader में वास्तव में क्या implemented है?

| Layer | Status | Boundary |
|---|---|---|
| RC-1 | ✅ bounded implemented | source/version/session + evidence-linked artifacts |
| RC-2 | ✅ bounded implemented | caller-supplied Structural Document Map |
| RC-3 | ✅ bounded implemented | deterministic explicit multi-pass mechanics |
| RC-4 | ✅ bounded implemented | source-linked pre-admission proposition extraction |
| RC-5 | ✅ bounded implemented | same-session relation candidates |
| RC-6 | ✅ bounded implemented | bounded long-context strategy |
| RC-7 | ✅ bounded implemented | explicit cross-document candidate links |
| RC-9 | ✅ implemented | deterministic lexical PRE-ADMISSION candidate discovery |
| Semantic comparator | 🧊 frozen evaluation | runtime authorization = false |
| NLI neutral-filter | 🧊 frozen gate fail | runtime authorization = false |
| RRTIC-v1 | 🧩 architecture contract | runtime provider = false |
| dedicated/full Reader Core | ❌ false | implemented claim नहीं |

```text
reader_core_rc1_skeleton               = true
reader_core_rc2_structural_map         = true
reader_core_rc3_multi_pass_mechanics   = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates    = true
reader_core_rc6_long_context_strategy  = true
reader_core_rc7_cross_document_links   = true
dedicated_reader_core                  = false
semantic_hybrid_reader_runtime         = false
nli_reader_runtime_filter              = false
rrtic_runtime_authorization            = false
```

Canonical compatibility literal:

```text
reader_core_rc5_relation_candidates = true
```

Important proposition boundary:

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
```

## 🔎 RC-9 — current retrieval baseline

RC-9 **deterministic lexical PRE-ADMISSION candidate discovery** है। यह semantic understanding, proposition identity या truth verification नहीं है।

Historical paired K=5 control:

```text
useful hits:               15 / 16
Recall@5:                  0.937500
Precision@5:               0.187500
MRR:                       0.895833
paired hard-negative rate: 1.000000
classification: LEXICAL_BASELINE_EXPOSES_MEASURED_GAP
```

## 🧪 Semantic comparator और NLI से क्या सीखा?

### Comparator v1

Frozen classification:

`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`

Semantic recall recovered, लेकिन discrimination gate fail हुआ। इसलिए यह **evaluation-only** है; semantic/vector runtime authorized नहीं है।

### NLI neutral-filter v1

Frozen classification:

`NLI_NEUTRAL_FILTER_GATE_FAILED`

NLI label proposition identity नहीं है और independent factual source भी नहीं। Runtime NLI filter authorized नहीं है।

## 🧩 RRTIC-v1 क्या है — और क्या नहीं

RRTIC-v1 एक **architecture contract for typed inspection / suspicion** है। यह runtime model/provider, reranker, semantic retriever, proposition-identity oracle, evidence admission authority, contradiction adjudicator या Canon writer नहीं है।

```text
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
semantic_hybrid_reader_runtime=false
```

## 🛡️ Authority firewall

- **Guardian** structural integrity / policy boundary है; truth oracle नहीं।
- **TruthGate** L3 admission authority है।
- **TrustSnapshot** deny-dominant reconciliation देता है।
- **CanonicalView** strict trusted read-time projection है।
- TRACE / provenance auditability देता है; provenance proof of truth नहीं है।

## 🧠 सामान्य memory और retrieval तरीकों से Crystal कैसे अलग है

यह architectural positioning तालिका है, leaderboard नहीं। अलग-अलग प्रणालियाँ एक ही व्यापक समस्या की अलग परतें हल कर सकती हैं।

| दृष्टिकोण | मुख्य जोर | Crystal का अलग जोर |
|---|---|---|
| 📦 पारंपरिक vector RAG (Classic vector RAG) | generation के लिए relevant context पुनर्प्राप्त करना | relevance, evidence, identity और Canon authority से अलग रहती है |
| 🧠 एजेंट मेमोरी प्रणालियाँ (agent memory systems) | उपयोगी agent/user context बनाए रखना | provenance, admission boundaries और auditable trusted-state transitions |
| 🕸 ग्राफ / समय-आधारित मेमोरी प्रणालियाँ (graph / temporal-memory systems) | relationships और बदलते context को दर्शाना | खोजे गए संबंध तब तक candidates रहते हैं जब तक explicit authority requirements पूरी न हों |
| 💠 Crystal | evidence-first local memory + Reader boundaries | local-first trusted-state separation, deny-safe authority और research/runtime का स्पष्ट भेद |

बाहरी प्रणालियाँ समय के साथ बदलती हैं। दिनांकित, source-linked तुलना [Deep System Overview](./docs/OVERVIEW.md) में है; यह README बदलते third-party products को स्थायी project truth नहीं बनाता।

Public read-only surfaces:

```text
HTTP /ask
CLI ask
MCP search
     ↓
core.query_pipeline.query()
     ↓
strict read-only canonical projection
```

ये surfaces facts create नहीं करतीं, ESM mutate नहीं करतीं और L3 में write नहीं करतीं। Explicit ingest अलग write path है।

## ⚖️ विरोधाभास पर निर्णय

```text
अनसुलझा विरोधाभास
        ↓
ContradictionReport
        ↓
सीमित दायरे वाला curator + capability + lease
        ↓
COEXIST / CONTEXTUALIZE / SUPERSEDE
        ↓
audited canonical write path
```

कोई स्वतः winner नहीं चुना जाता। Curator अपने दायरे की capability और lease के भीतर जवाबदेह actor तथा reason के साथ एक स्पष्ट disposition चुनता है; निर्णय audited canonical write path से लागू होता है।

- `COEXIST` — अलग contexts में लागू दावों को साथ रहने देना।
- `CONTEXTUALIZE` — दावों के अलग contexts को स्पष्ट करना, न कि किसी एक को स्वतः विजेता मानना।
- `SUPERSEDE` — supersede करने के लिए चुने गए canonical facts को explicit targets के रूप में निर्दिष्ट करना।

विवरण: [conflict-resolution surfaces](./docs/CONFLICT_RESOLUTION_SURFACES.md) और [curator authorization तथा lease](./docs/TOPIC_FACETS_AND_CURATOR_IAM.md)।

## 🗄️ Storage reality

```text
SQLite
└── ordinary active local-first runtime

PostgreSQL 16 + pgvector
└── optional inactive target
    ├── explicit optional dependency
    ├── transactional import / equivalence checks
    └── active=false
```

Successful import activation, backend selection, cutover, rollback, dual-write, ANN acceptance या TruthGate admission नहीं है।

```text
physical L3 != strict Canon
successful import != backend activation
```

## 💶 Grant truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
status: submitted / not selected / not awarded
```

लगभग €50,000 केवल planning/transparency context है; approved budget या payment commitment नहीं। Agreement से पहले merged work existing baseline है।

## 🧾 Historical runtime evidence

पुराने runtime checkpoint को provenance के रूप में रखा गया है, current test-count claim के रूप में नहीं:

```text
checkpoint: bbd816c09dd39a02e6de6c1014438490572f40f6
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
```

Current acceptance हमेशा exact GitHub CI से तय होता है।

## 🚧 Explicit non-claims

Crystal निम्न claims नहीं करता:

- universal truth / zero hallucinations;
- AGI या consciousness;
- dedicated Reader Core implemented;
- semantic/vector Reader runtime enabled;
- RRTIC runtime authorized;
- NLI runtime filtering enabled;
- active PostgreSQL runtime;
- automatic backend switching/cutover/rollback/dual-write;
- legal/GDPR/security certification;
- native-speaker editorial certification;
- NLnet award या approved ~€50k budget।

## 🚀 Quickstart

```bash
git clone https://github.com/velantrian/velantrim-exocortex-crystal.git
cd velantrim-exocortex-crystal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
python -m pytest -q
python scripts/eval_gate.py --out-dir eval-artifacts
```

## 📚 आगे पढ़ने के लिए

### 👤 मानव पाठकों के लिए परिचय

- [Deep System Overview](./docs/OVERVIEW.md)
- [Documentation map](./docs/DOCUMENTATION_MAP.md)
- [Architecture overview](./docs/ARCHITECTURE_OVERVIEW.md)
- [Full architecture](./docs/ARCHITECTURE.md)

### 🤖 AI / एजेंट

- [Special for AI](./docs/ai/README.md)
- [Current State for AI](./docs/ai/CURRENT_STATE.md)
- [Implementation manifest](./docs/status/implementation-manifest.json)
- [Status](./docs/STATUS.md) · [Implementation Status](./docs/IMPLEMENTATION_STATUS.md)

### 🔬 सत्यापन / due diligence

- [TEST_REPORT](./TEST_REPORT.md)
- [Reviewer Guide](./docs/REVIEWER_GUIDE.md)
- `eval/**`, architecture contracts, and exact GitHub commit / CI evidence

### 🌍 स्थानीयकरण, योगदान और शासन

- [Localization policy](./docs/LOCALIZATION_POLICY.md) · [Translation status](./docs/TRANSLATION_STATUS.md)
- [Contributing](./CONTRIBUTING.md) · [Security](./SECURITY.md) · [Governance](./GOVERNANCE.md)

License: [AGPL-3.0](./LICENSE).
### NLnet grant-only update

> Grant-only update; the full translation checkpoint remains historical; current post-#519 reconciliation is IN_PROGRESS and reviewer check pending.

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

---

## Historical post-#519 semantic parity — 2026-11-29 checkpoint

यह अनुच्छेद `main@b663aa8eeb78569337b2353f0462fe230ea913cf` पर 2026-11-29 की ऐतिहासिक source-first draft स्थिति दर्ज करता है। उस समय हिन्दी दस्तावेज़ unmerged थे; यह वाक्य अब वर्तमान publication स्थिति नहीं है।

**वर्तमान प्रकाशन स्थिति:** PR #520 `main@383926ec7981462e60bad62c8334f1d5a5ede4e0` में `MERGED` है; अंतिम PR HEAD `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741` है। Post-merge hosted CI [46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) में 9/9 `SUCCESS` है। प्रकाशन संपादकीय स्वीकृति नहीं है: हिन्दी संपादकीय समीक्षा अभी `IN_PROGRESS` है और native-speaker certification नहीं हुई है। Arabic RTL/bidi दृश्य समीक्षा `NOT TESTED` है।

### Confirmed lineage और bounded erasure

- SQLite schema **v7** में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं।
- Lineage केवल संबंधित authenticated curator path पर एक source को explicit रूप से confirm करने के बाद बनती है। सामान्य conflict `SUPERSEDE` अपने-आप causality का प्रमाण नहीं है।
- Durable L1 lineage और captured legacy L3-only target IDs से bounded cascade continuation/recovery संभव है; recovery नई Guardian/TruthGate admission नहीं है। Physical L3 projection अलग retryable store operation है, distributed transaction नहीं।
- सभी producer paths की lineage completeness और multi-source lineage सिद्ध नहीं हैं। Automatic re-formation या erased knowledge का automatic re-ingest लागू/authorized नहीं है।
- Active-store erasure backups, exports, remote/provider copies या independent databases की global deletion नहीं है; distributed atomicity/exactly-once और GDPR/legal compliance का दावा नहीं किया जाता।
- Draft PR #518 अलग candidate है और उसका incompatible `erasure_cascade_targets(parent_id, derived_id)` schema है; reviewed schema migration/unification के बिना उसे #519 के साथ न मिलाएँ और उसे closed न मानें। PR #506 प्रस्तावित documentation change है, merged नहीं।

### Evidence और lifecycle boundary

Historical independent-acceptance discrepancy `142 passed + 3 scenario failures` **UNRESOLVED** है; scenario names/logs अज्ञात हैं, इसे नया run, refutation या resolved result न समझें। Hosted main CI run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) में 9/9 checks SUCCESS हैं; यह पहले से उपलब्ध main evidence है, इस स्थानीय documentation task का test run नहीं।

Invariant chain: `retrieval != evidence`; `evidence != truth`; `physical L3 != strict Canon`; `implemented != activated`; `tested != authorized`; `lineage != admission`; `recovery != new admission`। पुराने inline source SHA, dates, `CURRENT` markers और metrics अपने historical checkpoint/provenance अर्थ में सुरक्षित हैं; वे #519 के बाद का current localization certification नहीं हैं।


### Current lifecycle और evidence standing

Merged V1 baseline `COMPLETE / 100% / FREEZE-STABILITY` है; V1 P0/P1 `0 / 0`, post-V1 governance Issue #432 `CLOSED / COMPLETED`, और automatic next milestone `NONE` हैं। PR #464 का public evidence-standing hardening भी लागू सीमा है: `VERIFIED` fact को current public grounding में exact `TrustSnapshot`-resolved claim से बंधी qualifying replayable evidence बनाए रखनी होगी; matching fact ID, historical verdict या sealed receipt पर्याप्त नहीं, और support loss falsity सिद्ध नहीं करता।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

## हिन्दी D1–D5 दस्तावेज़
- [हिन्दी दस्तावेज़ का प्रवेश पृष्ठ — README](./docs/hi/README.md)
- [त्वरित शुरुआत — QUICKSTART](./docs/hi/QUICKSTART.md)
- [स्थिति — STATUS](./docs/hi/STATUS.md)
- [कार्यान्वयन स्थिति — IMPLEMENTATION_STATUS](./docs/hi/IMPLEMENTATION_STATUS.md)
- [वास्तुकला का अवलोकन — ARCHITECTURE_OVERVIEW](./docs/hi/ARCHITECTURE_OVERVIEW.md)
- [सुरक्षा, गोपनीयता और विफलताएँ — SAFETY_PRIVACY_AND_FAILURES](./docs/hi/SAFETY_PRIVACY_AND_FAILURES.md)
- [भंडारण और प्राधिकरण की सीमाएँ — STORAGE_AND_AUTHORITY_BOUNDARIES](./docs/hi/STORAGE_AND_AUTHORITY_BOUNDARIES.md)
- [समीक्षक मार्गदर्शिका — REVIEWER_GUIDE](./docs/hi/REVIEWER_GUIDE.md)
- [अनुदान का अवलोकन — GRANT_OVERVIEW](./docs/hi/GRANT_OVERVIEW.md)
- [शब्दावली — GLOSSARY](./docs/hi/GLOSSARY.md)
- [विस्तृत संदर्भ मार्गदर्शिका — EXTENDED_REFERENCE_GUIDE](./docs/hi/EXTENDED_REFERENCE_GUIDE.md)
