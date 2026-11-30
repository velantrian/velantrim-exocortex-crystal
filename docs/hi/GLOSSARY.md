## Post-#519 status — IN_PROGRESS / reviewer check pending

यह पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अनुरूप reconciliation overlay है; PR #519 merged और Issue #504 closed हैं। पुराने `CURRENT`/open/proposal/legacy-only संदर्भ historical checkpoint provenance हैं। पूर्ण तकनीकी सीमा [Status](./STATUS.md) और [Architecture](./ARCHITECTURE_OVERVIEW.md) में है; native-speaker review और Arabic/RTL visual rendering जाँच अभी नहीं हुई है।

<!-- translation-source: docs/GLOSSARY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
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
# Crystal शब्दावली और claim discipline

Current bounded Reader vocabulary:

```text
RC-1 source/evidence-linked skeleton
RC-2 structural document map
RC-3 bounded multi-pass mechanics
RC-4 source-linked proposition extraction
RC-5 same-session relation candidates
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
```

- **source owner:** proposition/source attribution का owner; generated wording इसे silently बदल नहीं सकती।
- **proposition presentation category:** source claim किस रूप में प्रस्तुत हुआ — जैसे factual assertion, author opinion, hypothesis, conditional या quoted speech।
- **POSSIBLE_CONTRADICTION / EXCEPTION / QUALIFICATION / TENSION:** RC-5 relation-candidate vocabulary; इनमें से कोई अपने-आप adjudicated relation नहीं है।
- **Reader candidate:** inspection/adjudication candidate; admitted evidence नहीं।
- **relation candidate:** RC-5 bounded relation proposal; admitted relation नहीं।
- **cross-document link:** RC-7 candidate link; Canon relation नहीं।
- **RC-9:** deterministic lexical PRE-ADMISSION candidate discovery; semantic truth engine नहीं।
- **Semantic comparator v1:** frozen evaluation, `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`; runtime authorization नहीं।
- **NLI neutral-filter v1:** frozen evaluation, `NLI_NEUTRAL_FILTER_GATE_FAILED`; NLI label proposition identity नहीं।
- **RRTIC-v1:** typed inspection/suspicion architecture contract; runtime provider/adjudicator/Canon writer नहीं।
- **Guardian:** structural integrity/policy boundary; truth oracle नहीं।
- **TruthGate:** L3 admission authority।
- **TrustSnapshot:** deny-dominant reconciliation।
- **CanonicalView:** strict trusted read-time projection।
- **physical L3:** multi-status storage; अपने-आप strict Canon नहीं।
- **retrieval score / similarity:** ranking/inspection signals; evidence या identity नहीं।
- **provenance:** origin/audit trace; proof of truth नहीं।
- **SQLite:** ordinary active local-first profile।
- **PostgreSQL/pgvector:** optional inactive target, `active=false`; import success activation नहीं।
- **dedicated Reader Core:** `false`; implemented claim नहीं।
- **semantic/vector Reader runtime:** `false`।
- **NLnet:** submitted / not selected / not awarded।
- **लगभग €50,000:** planning/transparency context only; approved budget/payment commitment नहीं; budget change: none।

```text
physical L3 != strict Canon
```

Legal/GDPR/security या native-speaker editorial certification claim नहीं है।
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


### Post-#519 terms

**Confirmed single-source lineage** — authenticated curator द्वारा supported path पर explicit exactly-one-source confirmation के बाद दर्ज content-free relation; ordinary `SUPERSEDE` causal proof नहीं।

**Cascade target snapshot** — `source_fact_id`, `dependent_fact_id`, `captured_at` वाले durable content-free target IDs; bounded recovery का आधार, नई admission या global erasure का प्रमाण नहीं।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
