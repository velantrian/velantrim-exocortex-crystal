## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: hi -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Safety, privacy और failure boundaries

**Source:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

यह overview tests, security review या legal advice का विकल्प नहीं है।

## Epistemic safety

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian और TruthGate admission boundaries हैं। Public queries read-only हैं; explicit
ingest अलग write path है। Crystal truth या zero hallucinations guarantee नहीं करता;
unsupported state को block, label, refuse या auditable बनाना लक्ष्य है।

## Local boundary

Default installation में mandatory cloud, LLM, telemetry या analytics नहीं। SQLite ordinary
active profile है। Durable `auto` optional LadybugDB या SQLite चुनकर choice lock करता है;
Mock explicit dev/test state है। PostgreSQL/pgvector केवल operator inactive target है और
`active=false` रहता है।

## Data और optional expansion

Claims, metadata, provenance, epistemic state, graph, restrictions, erasure/audit records,
Receipts, outbox, bundles, backups और exports store हो सकते हैं। Data केवल explicit
Anthropic, remote Neo4j, Wikidata, Redis, PostgreSQL migration, wider API या external copies
से local boundary से बाहर जाता है।

## Encryption और secrets

`VELANTRIM_ENCRYPTION_KEY` selected L1 fields protect करता है; L3, backups, exports,
Receipts, logs और temporary files automatically covered नहीं। Host encryption और key
management आवश्यक हो सकते हैं। Credentials profiles, bundles, receipts, logs, issues या
Notion में नहीं रखने चाहिए।

## API, privacy और erasure

API baseline authentication और loopback उपयोग करता है। External exposure के लिए TLS,
reviewed authentication, least privilege, limits, monitoring और incident handling चाहिए।
Access, rectification, restriction, erasure और processing record engineering controls हैं,
GDPR certification नहीं। Active store erasure independent copies को globally नहीं मिटाता।

## Safe failure responses

| Class | Expected behaviour |
|---|---|
| Unsupported claim | block, label या bounded refusal |
| Read-only mutation | reject / no state change |
| Profile conflict | backend cache से पहले failure |
| Missing dependency | explicit error, no hidden Mock |
| Import failure | rollback, `active=false` |
| Evidence mismatch | verification failure |
| Receipt/audit tampering | digest/hash failure |
| Oversized migration | limits पर fail closed |
| Network exposure | explicit और authenticated only |
| Copy after erasure | separate inventory/deletion |

## Non-claims

Crystal security/legal/GDPR certification, arbitrary-scale proof, active PostgreSQL runtime,
automatic migration system, perfect truth guarantee, AGI/consciousness या awarded NLnet grant
का प्रमाण नहीं है।

Details: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md) और [English summary](../SAFETY_PRIVACY_AND_FAILURES.md)।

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


### Bounded memory-lifecycle maintenance

#519 के बाद भी local-first boundary बनी रहती है। L1 durable lineage और L3 target snapshot cleanup को retry किया जा सकता है, पर अलग physical projection distributed atomicity नहीं बनती। Active store मिटाने के बाद backups, exports, remote/provider और independent copies अलग inventory/deletion policy मांगते हैं।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
