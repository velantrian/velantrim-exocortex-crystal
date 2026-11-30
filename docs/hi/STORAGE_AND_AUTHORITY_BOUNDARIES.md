## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/STORAGE_AND_AUTHORITY_BOUNDARIES.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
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
# Storage और Authority सीमाएँ

Crystal में persistence, retrieval और epistemic authority अलग identities हैं।

```text
storage profile = deployment identity
physical L3 = multi-status storage
strict Canon = trusted read projection
retrieval score = ranking signal
Reader candidate != admitted evidence
migration proof != claim proof
```

## Authority firewall

```text
coverage != comprehension proof
pass completion != comprehension proof
EXTRACTED_PROPOSITION != verified fact
retrieval match != evidence
similarity != identity
ranking != epistemic authority
repetition != corroboration
candidate discovery != candidate adjudication
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
physical L3 != strict Canon
```

Guardian structural integrity/policy boundary है, truth oracle नहीं। TruthGate L3 admission authority है। TrustSnapshot deny-dominant reconciliation और CanonicalView strict trusted projection देते हैं। Trace/provenance audit evidence है, truth proof नहीं।

## Reader और storage interaction

RC-1…RC-7 bounded Reader artifacts तथा RC-9 lexical PRE-ADMISSION discovery केवल candidates/inspection surfaces देते हैं। Frozen semantic comparator `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` और NLI result `NLI_NEUTRAL_FILTER_GATE_FAILED` runtime authorization नहीं देते। RRTIC-v1 architecture-only है।

```text
RC-1
RC-2
RC-3
RC-4
RC-5
dedicated_reader_core=false
semantic_hybrid_reader_runtime=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
```

## Active / inactive storage truth

SQLite सामान्य active local-first profile है। PostgreSQL 16 + pgvector optional inactive target है:

```text
verified bundle
→ transactional inactive import
→ independent exact-state equivalence
→ active=false
```

Successful import/equivalence activation, backend selection, TruthGate admission, cutover, rollback, fencing या dual-write नहीं है।

## Read/write separation

Public queries `core.query_pipeline.query()` से read-only जाती हैं। Explicit `ingest` अलग admission-capable write path है।

## Secrets और copies

Credentials profiles, bundles, receipts, logs, GitHub या Notion में नहीं रखने चाहिए। Backup/export/migration independent copies बना सकते हैं; active-store erasure उन्हें globally delete नहीं करता। Selected L1 encryption universal encryption नहीं है।

## Non-claims

Crystal active PostgreSQL runtime, automatic backend switching, dedicated Reader Core, semantic/vector Reader runtime, RRTIC/NLI runtime authorization, production multi-tenancy, universal truth या legal/security/GDPR certification का दावा नहीं करता। NLnet submitted / not selected / not awarded है।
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


### Durable lineage boundary

`fact_lineage` और `erasure_cascade_targets` schema v7 के content-free records हैं। L1 journal और physical L3 projection अलग authority/storage operations हैं; pending intent recovery नई admission नहीं है। Source restriction, secret limits और independent-copy deletion boundaries अपरिवर्तित हैं।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
