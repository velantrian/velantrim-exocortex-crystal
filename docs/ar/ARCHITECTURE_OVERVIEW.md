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

<!-- translation-source: docs/ARCHITECTURE_OVERVIEW.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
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
# نظرة عامة على بنية Crystal

هذه ترجمة current لحدود البنية العامة؛ الحقيقة التنفيذية الحاكمة تبقى في الكود والاختبارات والـ CI والعقود الإنجليزية.

## 🧠 Reader bounded architecture

```text
RC-1 source/version/session skeleton
   ↓
RC-2 Structural Document Map
   ↓
RC-3 explicit multi-pass mechanics
   ↓
RC-4 EXTRACTED_PROPOSITION candidates
   ↓
RC-5 relation candidates
   ↓
RC-6 bounded long-context working sets
   ↓
RC-7 cross-document candidate links
   ↓
RC-9 lexical PRE-ADMISSION discovery
   ↓
RRTIC-v1 typed inspection contract
```

RC-1 وRC-2 وRC-3 وRC-4 وRC-5 طبقات implemented bounded، كما أن RC-6 وRC-7 مدمجان. وجودها لا يعني dedicated/full Reader Core.

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
```

## 🛡️ Authority firewall

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
coverage != comprehension proof
pass completion != comprehension proof
```

RC-5 relation candidate — بما في ذلك `POSSIBLE_CONTRADICTION` — لا يصبح admitted evidence أو confirmed contradiction تلقائياً.

## 🏛️ Memory / authority

```text
L0 working cache
L1 operational state
L2 pending/review
physical L3 multi-status graph
        ↓
Guardian → TruthGate
        ↓
TrustSnapshot → CanonicalView STRICT
```

**physical L3 != strict Canon**. التخزين الفيزيائي لا يحدد وحده ما يمكن عرضه كحقيقة موثوقة.

## 🔐 Public query boundary

```text
HTTP /ask | CLI ask | MCP search
              ↓
core.query_pipeline.query()
              ↓
strict read-only canonical projection
```

Public query surfaces read-only؛ لا facts writes ولا Canon mutation.

## 🗄️ Storage profiles

SQLite هو ordinary active local-first profile. PostgreSQL/pgvector هو optional inactive import/equivalence target مع `active=false`. نجاح import أو hash equivalence لا يعني activation أو backend switching.

## 🔬 Research layers

RC-9 يقدم deterministic lexical candidate discovery. Comparator v1 وNLI neutral-filter v1 frozen evaluation results؛ كلاهما لا يملك runtime authorization. RRTIC-v1 عقد typed inspection لا يفلتر أو يعيد الترتيب أو يحسم الهوية أو التناقض تلقائياً.

## 🚫 Non-claims

لا يوجد automatic semantic matching كسلطة، ولا evidence admission تلقائي، ولا contradiction adjudication تلقائي، ولا dedicated Reader Core، ولا active PostgreSQL Reader runtime. NLnet remains submitted / not selected / not awarded.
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
