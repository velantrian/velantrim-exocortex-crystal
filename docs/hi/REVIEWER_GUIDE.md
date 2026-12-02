## Post-#519 reconciliation — IN_PROGRESS / reviewer check pending

यह हिन्दी पृष्ठ merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf` के अर्थ के साथ documentation reconciliation overlay है; native-speaker review अभी नहीं हुआ है। PR #519 merged है और Issue #504 closed है—पुराने खुले/open या proposal संदर्भ केवल historical checkpoint provenance हैं।

SQLite schema v7 में content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` और `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` हैं। Lineage केवल authenticated curator के explicit exactly-one-source supersede path पर बनती है; ordinary conflict `SUPERSEDE` causality का प्रमाण नहीं है। Producer-path coverage पूर्ण सिद्ध नहीं है और multi-source lineage समर्थित नहीं है। Durable L1 lineage तथा captured legacy L3-only target IDs से bounded cascade continuation/recovery हो सकती है; recovery नई admission नहीं है। Physical L3 projection अलग operation है, distributed transaction नहीं।

यह global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance या complete producer coverage का दावा नहीं करता। Draft PR #518 अलग conflicting candidate है और `erasure_cascade_targets(parent_id, derived_id)` नाम/स्कीमा को reviewed migration/unification के बिना नहीं मिलाना चाहिए। Historical discrepancy `142 passed + 3 scenario failures` अभी **UNRESOLVED** है और नया test नहीं; exact-main hosted CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) का 9/9 SUCCESS केवल पहले से मौजूद hosted evidence है। Arabic/RTL rendering की visual जाँच नहीं की गई है। Retrieval ≠ evidence ≠ truth; physical L3 ≠ strict Canon; implemented ≠ activated; tested ≠ authorized; lineage ≠ admission; recovery ≠ new admission।

<!-- translation-source: docs/REVIEWER_GUIDE.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: hi -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Reviewer Guide — Velantrim Exo-Cortex Crystal

**English source checkpoint:** `main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`  
यह maintained orientation है। Implementation evidence अभी भी `main` का code, executable
tests, exact CI, [TEST_REPORT.md](../../TEST_REPORT.md) और
[manifest](../status/implementation-manifest.json) है।

## 1. क्या review करना है

Crystal AI systems के लिए public, local-first, source-grounded और auditable memory
infrastructure है। Verified baseline में typed claims, Guardian/TruthGate, multi-status L3
पर strict Canon read projection, read-only public queries, अलग explicit ingest path,
Receipts और auditable provenance शामिल हैं।

Crystal AGI, consciousness, universal truth, zero hallucinations, active PostgreSQL runtime,
automatic switching, production multi-tenancy, security/GDPR certification या awarded NLnet
grant का दावा नहीं करता।

## 2. Baseline reproduce करें

```bash
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

बदलने वाली metrics केवल English test report से लें।

## 3. Read/write boundary

```text
ask / receipt / MCP inspection → read-only
explicit ingest                → admission-capable write path
curator override               → explicit, attributed, audited
```

Public `ask` `core.query_pipeline.query()` उपयोग करता है और facts, ESM, L3, outbox,
episode links, embedding identity या unknown candidates को mutate नहीं कर सकता। Strict
grounding कम होने पर bounded refusal सुरक्षित expected behaviour है।

`ingest` लिखता है, पर admission evidence, claim type, policy और TruthGate पर निर्भर है।
Model output स्वयं को verified world fact प्रमाणित नहीं कर सकता।

## 4. Storage और migration

SQLite ordinary active local-first profile है। पहला durable `auto` optional LadybugDB
चुन सकता है यदि installed हो, अन्यथा SQLite; choice और non-secret locator lock होते हैं।
Ephemeral Mock में silent fallback निषिद्ध है।

PostgreSQL/pgvector अलग operator path है: verified bundle → version/TLS preflight → नया
inactive schema → serializable import → independent read-only re-hash → exact equivalence;
target `active=false` रहता है।

Import/equivalence activation, selection, TruthGate admission, strict Canon, cutover,
rollback, dual-write या production readiness नहीं है।

## 5. Security और privacy

Default operation को cloud, LLM, telemetry या analytics आवश्यक नहीं। Remote Neo4j,
Anthropic, Wikidata, Redis, PostgreSQL migration, wider API या copied backup/export केवल
explicit operator choice से boundary बढ़ाते हैं।

`VELANTRIM_ENCRYPTION_KEY` selected L1 fields की रक्षा करता है, हर L3, backup, bundle,
Receipt, log या temporary file की नहीं। Credentials और secret DSNs profiles, bundles,
receipts, logs, issues या Notion में नहीं जाने चाहिए।

Active local store से erasure backups, exports, operator copies, remote systems या third-party
data को स्वतः नहीं मिटाता।

## 6. Fail-closed checks

- Unsupported claims block, label या bounded refusal हों।
- Profile/locator conflict backend cache से पहले fail हो।
- Import failure rollback करे और `active=false` बनाए रखे।
- Evidence mismatch और Receipt/audit tampering detect हों।
- Oversized input limits पर fail हो।
- Missing optional dependency hidden durable switch न करे।
- External exposure के लिए TLS, authentication, least privilege और monitoring हों।

## 7. Checklist

- [ ] Current `main` और exact CI पहचाने गए।
- [ ] Read-only query और explicit ingest अलग हैं।
- [ ] Physical L3 और strict Canon अलग हैं।
- [ ] Inactive PostgreSQL import और activation अलग हैं।
- [ ] Network, secrets, encryption और erasure limits review हुए।
- [ ] Certification, production readiness या grant award infer नहीं किया गया।

English sources: [Reviewer Guide](../REVIEWER_GUIDE.md), [Security](../../SECURITY.md),
[Privacy](../../PRIVACY.md), [Failure Modes](../FAILURE_MODES.md) और
[Safety Summary](../SAFETY_PRIVACY_AND_FAILURES.md)।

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


### Current reviewer note — Issue #504 / PR #519

Review में यह अलग रखें: authenticated curator का explicit exactly-one-source confirmation lineage बनाता है; ordinary `SUPERSEDE` causal proof नहीं। Schema v7 durable IDs और legacy L3-only snapshots से unfinished cascade recovery देता है, पर recovery admission नहीं है। Producer completeness, multi-source lineage, global copies, GDPR, distributed exactly-once और automatic re-formation claims न निकालें। #518 incompatible Draft candidate है; #506 merged नहीं है।


<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
