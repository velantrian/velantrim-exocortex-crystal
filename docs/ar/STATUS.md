<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

> **حالة reconciliation الحالية:** `IN_PROGRESS` في Draft PR منفصل غير مدمج؛ فحص المراجع الأصليين والتحقق البشري/اللغوي ما زال pending. marker و`CURRENT`/SHA القديمة أدناه provenance تاريخية فقط، ولا تمثل freshness حالية. لم يُنفّذ RTL render للعربية، ولا تُدّعى native-speaker certification.

##

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما هذه المزامنة الوثائقية فهي Draft PR منفصل `IN_PROGRESS` وغير مدمج.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

# حدود PR #519 الحالية

عند `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أصبح PR #519 مدمجاً وأُغلق Issue #504. يستخدم SQLite schema v7 جدولي المحتوى الخالي: `fact_lineage(derived_fact_id, source_fact_id, created_at)` و`erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تُنشأ lineage إلا عبر مسار authenticated curator supersede مع تأكيد صريح لمصدر واحد بالضبط؛ أما conflict `SUPERSEDE` العادي فلا يثبت السببية. لا يثبت ذلك اكتمال producer paths ولا يدعم multi-source.

تستخدم bounded cascade continuation/recovery lineage durable في L1 مع target IDs الملتقطة legacy L3-only؛ recovery ليست new admission، وإسقاط L3 الفيزيائي منفصل وقابل لإعادة المحاولة وليس distributed transaction. لا يُدّعى حذف global-copy للنسخ الاحتياطية/exports/remote/provider/independent stores، ولا distributed atomicity/exactly-once، ولا automatic re-formation/re-ingest، ولا GDPR/legal compliance. يبقى Draft PR #518 مرشحاً متعارضاً مستقلاً بنفس الاسم وبالأعمدة `parent_id, derived_id`، ولا يُجمع دون migration/unification مراجَعة. التناقض التاريخي `142 passed + 3 scenario failures` ما زال `UNRESOLVED` وليس اختباراً جديداً؛ وExact-main hosted run `46235582855` هو evidence مستضاف موجود لـ `main` (9/9 SUCCESS)، وليس تشغيلًا محليًا جديدًا.

تبقى الفروق: retrieval != evidence، evidence != truth، physical L3 != strict Canon، implemented != activated، tested != authorized، lineage != admission، recovery != new admission.

<!-- translation-source: docs/STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- truthgate-v1-source: docs/STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: ar -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# Velantrim Crystal — الحالة الحالية

**حالة العرض:** Human-First / post-RC-9 / post-NLI / RRTIC-v1  
**دليل التشغيل التاريخي المحتفظ به:** `bbd816c09dd39a02e6de6c1014438490572f40f6`  
**الحقيقة الآلية:** [implementation manifest](../status/implementation-manifest.json)  
**الدليل التاريخي:** [TEST_REPORT.md](../../TEST_REPORT.md)

## TruthGate v1 — إعادة التحقق بعد PR #440

أُعيدت مراجعة صفحة D1 هذه مقابل التغيير الجوهري في السياسة الإنجليزية عند `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a`. أصبحت سياسة TruthGate الافتراضية لـ `WORLD_FACT` ثابتة ومحددة الإصدار: `DEFAULT_MIN_CONFIDENCE = 0.05` و`TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`. تبقى عملية التكيّف المحلية داخل العملية telemetry/research ولا تغيّر ضمنياً سلطة admission الافتراضية. لا يفعّل هذا التوضيح Reader/RAG/retrieval runtime أو PostgreSQL/pgvector، ولا يوسّع Canon، ولا ينقل أي authority إلى Titan. تبقى markers التاريخية السابقة provenance محفوظة.

## 📖 Reader الحالي

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
reader_core_rc6_long_context_strategy = true
reader_core_rc7_cross_document_links = true
dedicated_reader_core = false
```

RC-1…RC-7 هي طبقات bounded implemented. RC-9 هو deterministic lexical PRE-ADMISSION candidate discovery. Comparator v1 وNLI neutral-filter v1 نتائج تقييم frozen وليستا runtime stages. RRTIC-v1 عقد architecture/inspection فقط، من دون runtime provider authorization.

## 🛡️ حد السلطة

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
coverage != comprehension proof
pass completion != comprehension proof
candidate discovery != candidate adjudication
```

لا يملك Reader أو retrieval أو similarity أو NLI أو RRTIC حق تجاوز Guardian أو TruthGate أو evidence admission أو Canon.

## 🔐 الاستعلام العام

```text
HTTP /ask
CLI ask
MCP search
    ↓
core.query_pipeline.query()
    ↓
strict read-only canonical projection
```

هذه الواجهات read-only ولا تكتب facts أو physical L3 أو Canon.

## 🗄️ التخزين

```text
SQLite ordinary local-first          ACTIVE
PostgreSQL/pgvector import target     INACTIVE
PostgreSQL Reader activation          NOT AUTHORIZED
active=false
```

نجاح import أو equivalence لا يعني activation أو cutover أو switching أو dual-write.

## 🧪 دليل runtime التاريخي

يبقى هذا الدليل مثبتاً عند checkpoint التاريخي ولا يُقدّم باعتباره عدد اختبارات آخر milestone:

```text
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
7/7 Ring Zero mutants killed
9/9 permanent CI jobs
```

## 💶 المنحة

NLnet NGI0 Commons Fund: **submitted / not selected / not awarded**. نحو €50,000 planning context فقط، budget change: none. لا يوجد grant-award claim ولا legal/security/GDPR certification claim.

## 🚫 غير مصرح به حالياً

- dedicated/full Reader Core؛
- semantic/hybrid Reader runtime؛
- NLI runtime filter؛
- RRTIC runtime provider؛
- embeddings/ANN/vector Reader stack؛
- active PostgreSQL normal runtime؛
- automatic contradiction adjudication أو automatic winner selection.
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
