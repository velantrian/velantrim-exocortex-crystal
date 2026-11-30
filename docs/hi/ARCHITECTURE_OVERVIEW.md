## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/ARCHITECTURE_OVERVIEW.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- d3-locale: hi -->
<!-- d3-boundary: physical-l3-not-strict-canon -->
<!-- d3-boundary: public-query-read-only -->
<!-- d3-boundary: postgresql-active=false -->
<!-- d3-nonclaim: import-is-not-activation -->
<!-- d3-nonclaim: reader-core-not-implemented -->
<!-- d3-nonclaim: dedicated-reader-core-not-implemented -->
<!-- d3-nonclaim: nlnet-not-awarded -->
<!-- d3-reader: rc1-skeleton-implemented -->
<!-- d3-reader: rc2-structural-map-implemented -->
<!-- d3-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d3-reader: rc4-proposition-extraction-implemented -->
<!-- d3-reader: rc5-relation-candidates-implemented -->
# Crystal — Architecture Overview

यह Hindi architecture orientation current post-RC-9 / post-NLI / RRTIC-v1 truth को दर्शाती है।

## मुख्य flow

```text
Source / document
→ Reader RC-1 … RC-7 bounded artifacts
→ RC-9 lexical PRE-ADMISSION discovery
→ RRTIC-v1 typed suspicion / inspection
→ explicit evidence / review path
→ Guardian → TruthGate
→ physical L3
→ TrustSnapshot → CanonicalView STRICT
→ grounded output / bounded refusal
```

Discovery path authority path नहीं है।

## Reader layers

- **RC-1:** source/version/session + evidence-linked artifacts.
- **RC-2:** caller-supplied Structural Document Map.
- **RC-3:** deterministic bounded multi-pass mechanics.
- **RC-4:** source-linked pre-admission propositions.
- **RC-5:** same-session relation candidates.
- **RC-6:** bounded long-context strategy.
- **RC-7:** cross-document candidate links.
- **RC-9:** deterministic lexical PRE-ADMISSION candidate discovery.

```text
coverage != comprehension proof
pass completion != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
```

Semantic comparator frozen result: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`.

NLI frozen result: `NLI_NEUTRAL_FILTER_GATE_FAILED`.

RRTIC-v1 architecture contract typed inspection/suspicion तक सीमित है; यह runtime provider, semantic retriever, proposition identity, evidence admission, contradiction adjudication या Canon writing नहीं करता।

```text
dedicated_reader_core=false
semantic_hybrid_reader_runtime=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
```

## Memory और authority

- **L0:** ephemeral working context.
- **L1:** operational SQLite/WAL state.
- **L2:** pending/review staging.
- **physical L3:** multi-status graph storage.
- **TrustSnapshot:** deny-dominant reconciliation.
- **CanonicalView:** strict trusted read projection.

```text
physical L3 != strict Canon
retrieval match != evidence
similarity != identity
ranking != epistemic authority
provenance != proof of truth
```

Guardian structural/policy boundary है; TruthGate L3 admission authority है।

## Read/write separation

`HTTP /ask`, `CLI ask` और MCP search `core.query_pipeline.query()` के माध्यम से read-only हैं। Explicit ingest अलग admission-capable write path है।

## Storage

SQLite ordinary active local-first profile है। PostgreSQL/pgvector optional inactive import/equivalence target है और `active=false` रहता है। Import/equivalence activation, cutover, rollback, dual-write या automatic switching नहीं है।

## Grant / non-claims

NLnet submitted / not selected / not awarded है। Crystal dedicated Reader Core, semantic/vector Reader runtime, RRTIC runtime authorization, NLI runtime filter, universal truth, zero hallucinations या legal/security/GDPR certification का दावा नहीं करता।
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


### Lifecycle topology after #519

`authenticated curator + explicit exactly-one-source confirmation → content-free L1 lineage → captured L3 target IDs → bounded cascade recovery → separate physical L3 projection`। इस chain में ordinary `SUPERSEDE` से causality infer नहीं होती; recovery admission path को bypass नहीं करती।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
