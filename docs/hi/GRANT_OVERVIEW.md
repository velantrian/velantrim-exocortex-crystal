## Post-#519 status — IN_PROGRESS / reviewer check pending

यह पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अनुरूप reconciliation overlay है; PR #519 merged और Issue #504 closed हैं। पुराने `CURRENT`/open/proposal/legacy-only संदर्भ historical checkpoint provenance हैं। पूर्ण तकनीकी सीमा [Status](./STATUS.md) और [Architecture](./ARCHITECTURE_OVERVIEW.md) में है; native-speaker review और Arabic/RTL visual rendering जाँच अभी नहीं हुई है।

<!-- translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d4-locale: hi -->
<!-- translation-status: CURRENT -->
<!-- d4-boundary: physical-l3-not-strict-canon -->
<!-- d4-boundary: retrieval-score-not-evidence -->
<!-- d4-boundary: model-output-not-source-truth -->
<!-- d4-boundary: migration-proof-not-claim-proof -->
<!-- d4-nonclaim: import-is-not-activation -->
<!-- d4-nonclaim: reader-core-not-implemented -->
<!-- d4-nonclaim: nlnet-not-awarded -->
<!-- d4-nonclaim: security-legal-gdpr-not-certified -->
<!-- d4-nonclaim: native-speaker-editorial-not-certified -->
# परियोजना, अनुदान और शासन — वर्तमान सार

Crystal local-first, auditable AI memory/evidence infrastructure है। Grant-facing documentation architecture truth को बढ़ा-चढ़ाकर नहीं बताती।

## Current technical boundary

```text
RC-1 bounded Reader layer
RC-2 bounded Reader layer
RC-3 bounded Reader layer
RC-4 bounded Reader layer
RC-5 bounded Reader layer
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
physical L3 != strict Canon
retrieval match != evidence
similarity != identity
model output != source truth
migration proof != claim proof
import success != activation
```

Reader RC-1…RC-7 bounded implemented layers हैं। RC-9 deterministic lexical PRE-ADMISSION candidate discovery है। Dedicated Reader Core implemented नहीं है।

Frozen research evidence:

```text
SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED
NLI_NEUTRAL_FILTER_GATE_FAILED
```

RRTIC-v1 typed inspection/suspicion architecture contract है; runtime authorization नहीं।

```text
dedicated_reader_core=false
semantic_hybrid_reader_runtime=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
```

SQLite ordinary active local-first profile है। PostgreSQL/pgvector optional inactive target है और `active=false` रहता है।

## Funding truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

लगभग €50,000 केवल planning/transparency context है; approved budget या payment commitment नहीं। Agreement से पहले merged work existing baseline है और funded delta के रूप में दोबारा नहीं गिना जा सकता।

कोई legal, GDPR, security या native-speaker editorial certification claim नहीं है।

Historical runtime evidence `2078 passed / 13 skipped / 0 failed` और `9756 statements / 100.00% line coverage` retained provenance है, current test-count claim नहीं।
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


### Grant और merged-baseline accounting

#519 से जुड़ा merged work existing baseline है, नया funded delta नहीं। NLnet state `submitted / not selected / not awarded` है; लगभग €50,000 planning/transparency context है, approved budget या payment commitment नहीं। Documentation draft को merge या grant award न समझें।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
