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

<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: ar -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# حدود الأمن والخصوصية والفشل

**المصدر:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

لا يحل هذا الملخص محل الاختبارات أو المراجعة الأمنية أو الاستشارة القانونية.

## الأمن المعرفي

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

تبقى Guardian وTruthGate حدود القبول. الاستعلامات العامة read-only، وingest الصريح هو
مسار الكتابة المنفصل. لا يضمن Crystal الحقيقة أو انعدام الهلوسة؛ يجب حجب غير المدعوم أو
تعليمه أو رفضه أو جعله قابلاً للتدقيق.

## الحد المحلي

لا يحتاج التثبيت الافتراضي إلى cloud أو LLM أو telemetry أو analytics. SQLite هو الملف
النشط العادي. يمكن لـ `auto` الدائم اختيار LadybugDB الاختياري أو SQLite ويقفل الاختيار؛
Mock حالة dev/test صريحة. PostgreSQL/pgvector مجرد target غير نشط للمشغل مع `active=false`.

## البيانات والتوسع الاختياري

قد تُخزن claims وmetadata وprovenance والحالة المعرفية وgraph وrestrictions وسجلات
erasure/audit وReceipts وoutbox وbundles وbackups وexports. تخرج البيانات من الحد المحلي
فقط عند تفعيل Anthropic أو Neo4j البعيد أو Wikidata أو Redis أو ترحيل PostgreSQL أو API
أوسع أو نسخ خارجية بشكل صريح.

## التشفير والأسرار

يحمي `VELANTRIM_ENCRYPTION_KEY` حقول L1 مختارة، لا تلقائياً L3 وbackups وexports
وReceipts وlogs والملفات المؤقتة. يبقى تشفير المضيف وإدارة المفاتيح مطلوبين. لا يجوز أن
تدخل credentials في profiles أو bundles أو receipts أو logs أو issues أو Notion.

## API والخصوصية والمسح

يستخدم baseline الخاص بالـ API authentication وloopback. يحتاج العرض الخارجي إلى TLS
ومصادقة مراجعة وleast privilege وحدود وmonitoring وincident handling. Access وrectification
وrestriction وerasure وprocessing record ضوابط هندسية وليست اعتماد GDPR. مسح store النشط
لا يمسح النسخ المستقلة عالمياً.

## استجابات آمنة للفشل

| الفئة | السلوك المتوقع |
|---|---|
| Claim غير مدعوم | block أو label أو bounded refusal |
| تعديل read-only | reject / بلا تغيير حالة |
| تعارض profile | فشل قبل cache backend |
| غياب dependency | خطأ صريح بلا Mock خفي |
| فشل import | rollback، `active=false` |
| Evidence mismatch | verification failure |
| عبث Receipt/audit | فشل digest/hash |
| ترحيل كبير | fail closed عند الحدود |
| عرض شبكي | صريح ومصادق عليه فقط |
| بقاء نسخة بعد erasure | inventory ومسح منفصلان |

## عدم الادعاء

Crystal ليس اعتماداً أمنياً/قانونياً/GDPR، ولا دليلاً على scale غير محدود، ولا runtime
PostgreSQL نشطاً، ولا نظام ترحيل تلقائي، ولا ضمان حقيقة كاملة، ولا AGI/وعياً، ولا دليلاً
على منح NLnet.

التفاصيل: [Security](../../SECURITY.md)، [Privacy](../../PRIVACY.md)، [GDPR](../../GDPR.md)،
[Failure Modes](../FAILURE_MODES.md)، و[الملخص الإنجليزي](../SAFETY_PRIVACY_AND_FAILURES.md).
