## Post-#519 status — IN_PROGRESS / reviewer check pending

यह पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अनुरूप reconciliation overlay है; PR #519 merged और Issue #504 closed हैं। पुराने `CURRENT`/open/proposal/legacy-only संदर्भ historical checkpoint provenance हैं। पूर्ण तकनीकी सीमा [Status](./STATUS.md) और [Architecture](./ARCHITECTURE_OVERVIEW.md) में है; native-speaker review और Arabic/RTL visual rendering जाँच अभी नहीं हुई है।

<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d1-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d1-status: CURRENT -->
<!-- d2-source: main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- d2-status: CURRENT -->
<!-- d3-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d3-status: CURRENT -->
<!-- d4-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d4-status: CURRENT -->
<!-- d5-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d5-status: CURRENT -->
# 🇮🇳 Crystal हिंदी दस्तावेज़

यह current Hindi documentation gateway Human-First / post-RC-9 / post-NLI / RRTIC-v1 presentation truth पर refreshed है। किसी conflict में English primary source है।

## 🧭 Reading map

| Family | स्थिति | दस्तावेज़ |
|---|---|---|
| Root | `IN_PROGRESS` / reviewer check pending | [Hindi README](../../README.hi.md) |
| D1 | `IN_PROGRESS` / reviewer check pending | [Quick Start](./QUICKSTART.md) · [Status](./STATUS.md) · [Implementation](./IMPLEMENTATION_STATUS.md) |
| D2 | `IN_PROGRESS` / reviewer check pending | [Reviewer Guide](./REVIEWER_GUIDE.md) · [Safety/Privacy/Failures](./SAFETY_PRIVACY_AND_FAILURES.md) |
| D3 | `IN_PROGRESS` / reviewer check pending | [Architecture](./ARCHITECTURE_OVERVIEW.md) · [Storage/Authority](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) |
| D4 | `IN_PROGRESS` / reviewer check pending | [Grant Overview](./GRANT_OVERVIEW.md) · [Glossary](./GLOSSARY.md) |
| D5 | `IN_PROGRESS` / reviewer check pending | [Extended Reference Guide](./EXTENDED_REFERENCE_GUIDE.md) |

## 🔒 Freshness boundary

`CURRENT` का अर्थ recorded source/parity contract के विरुद्ध refreshed Reader-dependent presentation है। यह native-speaker editorial certification, legal/security/GDPR certification या future English semantic changes के बाद automatic freshness का दावा नहीं है।

D2 और Quick Start इस milestone में byte-preserved हैं क्योंकि उनकी governing source semantics नहीं बदलीं।

### 🧾 Historical compatibility

पुराना literal `REFRESH_NEEDED` केवल **historical RC-6 compatibility evidence** के रूप में रखा गया है। पुराना Hindi D1/D3/D4/D5 `CURRENT` checkpoint अब historical provenance है; वर्तमान state `IN_PROGRESS` है और reviewer check pending है।

[Localization policy](../LOCALIZATION_POLICY.md) · [Translation status](../TRANSLATION_STATUS.md)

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


### Post-#519 source boundary

इस gateway की `IN_PROGRESS` स्थिति बताती है कि संपादकीय समीक्षा लंबित है। `CURRENT` markers केवल पुराने source checkpoints की provenance हैं; वे वर्तमान technical truth, native-speaker certification या publication नहीं हैं।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
