<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

> **حالة reconciliation الحالية:** `IN_PROGRESS` في Draft PR منفصل غير مدمج؛ فحص المراجع الأصليين والتحقق البشري/اللغوي ما زال pending. marker و`CURRENT`/SHA القديمة أدناه provenance تاريخية فقط، ولا تمثل freshness حالية. لم يُنفّذ RTL render للعربية، ولا تُدّعى native-speaker certification.



### الحالة الحالية بعد #519
`IN_PROGRESS` / reviewer check pending في Draft PR غير مدمج. #519 merged و#504 closed في المصدر الإنجليزي؛ أما `CURRENT`/hash القديمة فهي historical provenance فقط. لا native-speaker certification ولا RTL render للعربية. راجع [الحالة العربية](./STATUS.md) و[حدود التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md).

<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما هذه المزامنة الوثائقية فهي Draft PR منفصل `IN_PROGRESS` وغير مدمج.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

### حدود #519 وIssue #504

في `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أُغلق Issue #504 عبر PR #519 المدمج: SQLite schema v7 يحفظ lineage خالية من المحتوى، وجدول `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تنشأ lineage إلا عبر authenticated curator path مع تأكيد صريح لمصدر واحد؛ وconflict `SUPERSEDE` العادي ليس إثباتًا للسببية. لا تثبت النتيجة اكتمال producer paths أو multi-source lineage. recovery ليست new admission، وإسقاط physical L3 منفصل وقابل لإعادة المحاولة؛ لا يُدّعى distributed atomicity/exactly-once أو حذف النسخ globalًا أو GDPR compliance أو automatic re-formation/re-ingest. يبقى Draft PR #518 منفصلًا وغير مدمج وبمخطط غير متوافق `erasure_cascade_targets(parent_id, derived_id)`. وتبقى نتيجة القبول التاريخية `142 passed + 3 scenario failures` في حالة `UNRESOLVED` ولم تُعد في هذه المهمة.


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
# 🇸🇦 توثيق Crystal بالعربية

هذه هي بوابة التوثيق العربي الحالي بعد تحديث Human-First / post-RC-9 / post-NLI / RRTIC-v1. تبقى الإنجليزية المصدر الحاكم عند أي تعارض، بينما تسجّل هذه الصفحة حالة freshness لكل عائلة وثائق بصورة صريحة.

## 🧭 المسار العربي الرئيسي

هذا هو مسار التنقل العربي الأساسي للقراء والمراجعين. ابدأ من [README العربي](../../README.ar.md)، ثم استخدم حزم D1–D5 التالية:

- **D1:** [البدء السريع](./QUICKSTART.md) · [الحالة](./STATUS.md) · [حالة التنفيذ](./IMPLEMENTATION_STATUS.md)
- **D2:** [دليل المراجع](./REVIEWER_GUIDE.md) · [السلامة والخصوصية والأعطال](./SAFETY_PRIVACY_AND_FAILURES.md)
- **D3:** [نظرة معمارية](./ARCHITECTURE_OVERVIEW.md) · [التخزين وحدود السلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md)
- **D4:** [ملخص المنحة والحوكمة](./GRANT_OVERVIEW.md) · [المعجم](./GLOSSARY.md)
- **D5:** [الدليل المرجعي الموسع](./EXTENDED_REFERENCE_GUIDE.md)

### English governing links (separate)

الإنجليزية هي اللغة المصدرية الحاكمة عند التعارض: [English STATUS](../STATUS.md) · [English IMPLEMENTATION_STATUS](../IMPLEMENTATION_STATUS.md) · [English Reviewer Guide](../REVIEWER_GUIDE.md) · [English Architecture Overview](../ARCHITECTURE_OVERVIEW.md) · [English Storage and Authority Boundaries](../STORAGE_AND_AUTHORITY_BOUNDARIES.md) · [Translation Status](../TRANSLATION_STATUS.md).

## 🧭 خريطة القراءة

| العائلة | الحالة | الوثائق |
|---|---|---|
| Root | `IN_PROGRESS` / reviewer check pending | [README العربي](../../README.ar.md) |
| D1 | `IN_PROGRESS` / reviewer check pending | [Quick Start](./QUICKSTART.md) · [الحالة](./STATUS.md) · [حالة التنفيذ](./IMPLEMENTATION_STATUS.md) |
| D2 | `IN_PROGRESS` / reviewer check pending | [دليل المراجع](./REVIEWER_GUIDE.md) · [السلامة والخصوصية والأعطال](./SAFETY_PRIVACY_AND_FAILURES.md) |
| D3 | `IN_PROGRESS` / reviewer check pending | [نظرة معمارية](./ARCHITECTURE_OVERVIEW.md) · [التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) |
| D4 | `IN_PROGRESS` / reviewer check pending | [ملخص المنحة](./GRANT_OVERVIEW.md) · [المعجم](./GLOSSARY.md) |
| D5 | `IN_PROGRESS` / reviewer check pending | [الدليل المرجعي الموسع](./EXTENDED_REFERENCE_GUIDE.md) |

## 🔒 حدود freshness

`CURRENT` هنا يعني أن Reader-dependent presentation تم تحديثه مقابل source/parity contract المسجّل. لا يعني ذلك native-speaker editorial certification، ولا legal/security/GDPR certification، ولا أن الوثيقة ستبقى current تلقائياً بعد أي تغيير إنجليزي لاحق.

D2 وQuick Start لم تتغير دلالاتهما المصدرية في هذا milestone ولذلك بقيا byte-preserved ضمن عقدهما المسجّل.

### 🧾 توافق تاريخي

الكلمة `REFRESH_NEEDED` محفوظة هنا كـ **historical RC-6 compatibility literal فقط**. لا تصف الحالة الحالية للوثائق العربية؛ الحالة الحالية لكل الحزم هي `IN_PROGRESS` / reviewer check pending كما هو موضح أعلاه؛ أما `CURRENT` القديمة فهي historical provenance.

[Localization policy](../LOCALIZATION_POLICY.md) · [Translation status](../TRANSLATION_STATUS.md)
