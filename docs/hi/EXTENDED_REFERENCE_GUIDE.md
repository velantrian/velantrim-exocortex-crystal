## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/EXTENDED_REFERENCE_POLICY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d5-locale: hi -->
<!-- translation-status: CURRENT -->
<!-- d5-boundary: physical-l3-not-strict-canon -->
<!-- d5-boundary: retrieval-score-not-evidence -->
<!-- d5-boundary: model-output-not-source-truth -->
<!-- d5-boundary: migration-proof-not-claim-proof -->
<!-- d5-nonclaim: import-is-not-activation -->
<!-- d5-nonclaim: reader-core-not-implemented -->
<!-- d5-nonclaim: dedicated-reader-core-not-implemented -->
<!-- d5-nonclaim: nlnet-not-awarded -->
<!-- d5-nonclaim: security-legal-gdpr-not-certified -->
<!-- d5-nonclaim: native-speaker-editorial-not-certified -->
<!-- d5-reader: rc1-skeleton-implemented -->
<!-- d5-reader: rc2-structural-map-implemented -->
<!-- d5-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d5-reader: rc4-proposition-extraction-implemented -->
<!-- d5-reader: rc5-relation-candidates-implemented -->
# विस्तृत संदर्भ मार्गदर्शिका

यह maintained Hindi orientation unstable evidence को duplicate किए बिना authoritative English contracts तक route करती है।

## Current Reader truth

```text
RC-1 … RC-7 = bounded implemented layers
RC-9 = deterministic lexical PRE-ADMISSION discovery
Semantic comparator = frozen evaluation only
NLI neutral-filter = frozen evaluation only
RRTIC-v1 = architecture contract only
```

Frozen classifications:

```text
SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED
NLI_NEUTRAL_FILTER_GATE_FAILED
```

Machine non-claims:

```text
dedicated_reader_core=false
semantic_hybrid_reader_runtime=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
```

Authority / compatibility boundaries:

```text
coverage != comprehension proof
pass completion != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
physical L3 != strict Canon
```

RC-5 relation vocabulary remains bounded candidate vocabulary:

```text
POSSIBLE_CONTRADICTION
EXCEPTION
QUALIFICATION
TENSION
```

Historical localization state word `REFRESH_NEEDED` is retained here as compatibility vocabulary only; पुराना Hindi D5 state `CURRENT` historical है; current state `IN_PROGRESS` / reviewer check pending है.

SQLite ordinary active local-first profile है। PostgreSQL/pgvector optional inactive target है, `active=false`; import/equivalence activation नहीं है।

NLnet proposal submitted / not selected / not awarded है। लगभग €50,000 planning context only है; budget change: none। कोई legal/GDPR/security या native-speaker editorial certification claim नहीं है।

Historical runtime checkpoint `bbd816c09dd39a02e6de6c1014438490572f40f6`, `2078 passed / 13 skipped / 0 failed` और `9756 statements / 100.00% line coverage` provenance के रूप में retained हैं।

## Authoritative routes

- [Extended Reference Policy](../EXTENDED_REFERENCE_POLICY.md)
- [Documentation Map](../DOCUMENTATION_MAP.md)
- [Current Status](../STATUS.md)
- [Architecture](../ARCHITECTURE.md)
- [Reader Core Architecture](../architecture/READER_CORE_ARCHITECTURE.md)
- [Translation Status](../TRANSLATION_STATUS.md)
- [Security](../../SECURITY.md)
- [Privacy](../../PRIVACY.md)
- [GDPR](../../GDPR.md)
- [Archive](../archive/README.md)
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


### Post-#519 routing note

Current draft को merged main के lifecycle और schema semantics के लिए `STATUS.md`, `IMPLEMENTATION_STATUS.md`, `ARCHITECTURE_OVERVIEW.md` और `STORAGE_AND_AUTHORITY_BOUNDARIES.md` के इस reconciliation भाग के साथ पढ़ें। पुराने `CURRENT`/`REFRESH_NEEDED` शब्द recorded historical compatibility vocabulary हैं; वे native-speaker certification या automatic freshness नहीं देते।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
