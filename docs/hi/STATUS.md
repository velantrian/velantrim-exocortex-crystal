## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- truthgate-v1-source: docs/STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: hi -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# Velantrim Crystal — वर्तमान स्थिति

यह Hindi status page current **post-RC-9 / post-NLI / RRTIC-v1** public architecture truth को प्रस्तुत करता है। Exact current repository truth हमेशा merged code, executable tests, exact CI और machine-readable manifests से तय होती है।

## TruthGate v1 — PR #440 के बाद पुनः-जाँच

इस D1 page को `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a` पर हुए material English policy change के विरुद्ध फिर से जाँचा गया है। `WORLD_FACT` के लिए default TruthGate policy अब fixed और versioned है: `DEFAULT_MIN_CONFIDENCE = 0.05`, `TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`। Process-local adaptation telemetry/research ही रहती है और default admission authority को चुपचाप नहीं बदलती। यह clarification Reader/RAG/retrieval runtime या PostgreSQL/pgvector को activate नहीं करती, Canon को expand नहीं करती और Titan को authority transfer नहीं करती। पुराने source markers historical provenance के रूप में बने रहते हैं।

## Reader स्थिति

```text
RC-1  bounded evidence-linked skeleton                  ✅
RC-2  caller-supplied structural map                    ✅
RC-3  deterministic bounded multi-pass mechanics        ✅
RC-4  source-linked proposition extraction              ✅
RC-5  same-session relation candidates                  ✅
RC-6  bounded long-context strategy                     ✅
RC-7  cross-document candidate links                    ✅
RC-9  lexical PRE-ADMISSION candidate discovery         ✅
semantic comparator runtime                             ❌
NLI neutral-filter runtime                              ❌
RRTIC runtime authorization                             ❌
dedicated Reader Core                                   ❌
```

Machine-bound compatibility names:

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
dedicated_reader_core = false
```

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
cross-document link != Canon relation
```

### Frozen research evidence

Semantic comparator v1:

`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`

NLI neutral-filter v1:

`NLI_NEUTRAL_FILTER_GATE_FAILED`

दोनों evaluation-only evidence हैं। Comparator/NLI results runtime authorization नहीं देते।

RRTIC-v1 typed inspection/suspicion architecture contract है; यह provider, reranker, proposition-identity oracle, evidence-admission authority, adjudicator या Canon writer नहीं है।

```text
dedicated_reader_core=false
semantic_hybrid_reader_runtime=false
rrtic_runtime_authorization=false
nli_reader_runtime_filter=false
```

## Authority स्थिति

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
physical L3 != strict Canon
provenance != proof of truth
```

Guardian structural/policy boundary है, truth oracle नहीं। TruthGate L3 admission authority है। TrustSnapshot deny-dominant reconciliation और CanonicalView strict trusted read projection देते हैं।

Public query path read-only है:

```text
HTTP /ask / CLI ask / MCP search
→ core.query_pipeline.query()
→ strict read-only canonical projection
```

## Storage स्थिति

SQLite ordinary active local-first profile है। PostgreSQL/pgvector optional inactive path है और `active=false` रहता है। Successful import/equivalence activation, cutover, backend selection या TruthGate admission नहीं है।

## Grant स्थिति

NLnet NGI0 Commons Fund proposal **submitted / not selected / not awarded** है। लगभग €50,000 planning/transparency context है; approved budget या payment commitment नहीं।

## Historical runtime evidence

Retained checkpoint: `bbd816c09dd39a02e6de6c1014438490572f40f6`.

```text
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
```

ये historical provenance हैं, current test-count claim नहीं। Current acceptance exact CI से आती है।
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


### Merged lifecycle state

V1 `COMPLETE / 100% / FREEZE-STABILITY` है; V1 P0/P1 `0 / 0` और post-V1 governance Issue #432 `CLOSED / COMPLETED` है। PR #519 वाला lifecycle fix maintenance contract है, नया admission या V1/V2 milestone नहीं। Public factual grounding में `VERIFIED` fact के लिए exact `TrustSnapshot`-resolved claim से qualifying replayable evidence आवश्यक है; stale evidence authority नहीं बनाती।

Permanent main CI matrix के नौ checks हैं: `code-quality`, `Ring Zero mutation gate`, `docs-status`, `test (3.11)`, `test (3.12)`, `jsonl-integrity`, `eval-gate`, `security`, `docker-build`। ऊपर दिया run `46235582855` इन checks का hosted evidence है, स्थानीय run नहीं।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
