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

<!-- translation-source: docs/STORAGE_AND_AUTHORITY_BOUNDARIES.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- d3-locale: ar -->
<!-- d3-boundary: physical-l3-not-strict-canon -->
<!-- d3-boundary: public-query-read-only -->
<!-- d3-boundary: postgresql-active=false -->
<!-- d3-nonclaim: import-is-not-activation -->
<!-- d3-nonclaim: nlnet-not-awarded -->
<!-- d3-reader: rc1-skeleton-implemented -->
<!-- d3-reader: rc2-structural-map-implemented -->
<!-- d3-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d3-reader: rc4-proposition-extraction-implemented -->
<!-- d3-reader: rc5-relation-candidates-implemented -->
<!-- d3-nonclaim: dedicated-reader-core-not-implemented -->
# حدود التخزين والسلطة في Crystal

## 🧱 هويات منفصلة

```text
storage profile = deployment identity
physical L3     = multi-status graph storage
strict Canon    = trusted read projection
migration proof = operation evidence
Reader relation = inspection candidate
```

**physical L3 != strict Canon**. كما أن انتقال بيانات ناجح لا يصبح claim evidence ولا TruthGate admission.

## 📖 Reader لا يملك سلطة التخزين المعرفية

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
```

RC-1 وRC-2 وRC-3 وRC-4 وRC-5 bounded implemented؛ RC-6/RC-7 أيضاً مدمجان. لكن:

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
coverage != comprehension proof
pass completion != comprehension proof
```

RC-5 `POSSIBLE_CONTRADICTION` أو أي Reader relation يبقى candidate إلى أن يمر بمسار evidence/adjudication المصرح به.

## 🗄️ SQLite

SQLite هو ordinary active local-first runtime profile. L1 وphysical L3 يمكن أن يكونا durable، لكن durability لا تساوي epistemic authority.

## 🐘 PostgreSQL/pgvector

PostgreSQL/pgvector موجود كـ optional inactive import/equivalence target:

```text
optional driver
→ explicit preflight
→ inactive target schema
→ serializable import
→ independent exact-state re-hash
→ equivalence receipt
→ active=false
```

`active=false` حاسم. import success != activation. لا يوجد automatic cutover أو rollback أو dual-write أو backend switching.

## 🔐 Public query boundary

```text
HTTP /ask
CLI ask
MCP search
     ↓
core.query_pipeline.query()
     ↓
read-only CanonicalView projection
```

لا تقوم هذه الواجهات بكتابة L3 أو تغيير ESM أو إنشاء facts.

## 🛡️ Authority path

```text
candidate / evidence proposal
        ↓
explicit admission path
        ↓
Guardian → TruthGate
        ↓
physical L3 state
        ↓
TrustSnapshot
        ↓
CanonicalView STRICT
```

Retrieval score أو similarity أو Reader relation أو NLI label أو RRTIC suspicion لا يتجاوز هذا المسار.

## 🚫 Non-claims

- dedicated/full Reader Core غير منفذ؛
- semantic/hybrid Reader runtime غير مصرح؛
- PostgreSQL normal runtime غير نشط؛
- active Reader pgvector/ANN غير مصرح؛
- automatic contradiction adjudication غير موجود؛
- NLnet submitted / not selected / not awarded.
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
