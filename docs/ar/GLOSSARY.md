<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

### الحالة الحالية بعد #519
`IN_PROGRESS` / reviewer check pending إلى حين اكتمال المراجعة اللغوية. #519 merged و#504 closed في المصدر الإنجليزي؛ أما `CURRENT`/hash القديمة فهي historical provenance فقط. لا native-speaker certification ولا RTL render للعربية. راجع [الحالة العربية](./STATUS.md) و[حدود التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md).

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما المراجعة اللغوية لهذه المزامنة الوثائقية فحالتها `IN_PROGRESS`.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

### حدود #519 وIssue #504

في `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أُغلق Issue #504 عبر PR #519 المدمج: SQLite schema v7 يحفظ lineage خالية من المحتوى، وجدول `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تنشأ lineage إلا عبر authenticated curator path مع تأكيد صريح لمصدر واحد؛ وconflict `SUPERSEDE` العادي ليس إثباتًا للسببية. لا تثبت النتيجة اكتمال producer paths أو multi-source lineage. recovery ليست new admission، وإسقاط physical L3 منفصل وقابل لإعادة المحاولة؛ لا يُدّعى distributed atomicity/exactly-once أو حذف النسخ globalًا أو GDPR compliance أو automatic re-formation/re-ingest. يبقى Draft PR #518 منفصلًا وغير مدمج وبمخطط غير متوافق `erasure_cascade_targets(parent_id, derived_id)`. وتبقى نتيجة القبول التاريخية `142 passed + 3 scenario failures` في حالة `UNRESOLVED` ولم تُعد في هذه المهمة.


<!-- translation-source: docs/GLOSSARY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d4-locale: ar -->
<!-- translation-status: CURRENT -->
<!-- d4-boundary: physical-l3-not-strict-canon -->
<!-- d4-boundary: retrieval-score-not-evidence -->
<!-- d4-boundary: model-output-not-source-truth -->
<!-- d4-boundary: migration-proof-not-claim-proof -->
<!-- d4-nonclaim: import-is-not-activation -->
<!-- d4-nonclaim: nlnet-not-awarded -->
<!-- d4-nonclaim: security-legal-gdpr-not-certified -->
<!-- d4-nonclaim: native-speaker-editorial-not-certified -->
# مسرد Crystal وضوابط الادعاءات

- **physical L3**: تخزين بياني متعدد الحالات؛ لا يساوي **strict Canon** تلقائياً.
- **strict Canon**: trusted read projection بعد تطبيق policy/authority، وليس كل ما يوجد في L3.
- **retrieval score**: ranking signal؛ ليس evidence.
- **model output**: مادة مولدة؛ ليست source truth مستقلة.
- **migration proof**: دليل على سلامة النقل/التكافؤ؛ ليس claim proof.
- **active=false**: target موجود لكنه غير مفعل كـ normal runtime.
- **Reader Core RC-1**: evidence-linked source/version/session skeleton.
- **Reader Core RC-2**: caller-supplied Structural Document Map.
- **Reader Core RC-3**: deterministic explicit multi-pass mechanics.
- **Reader Core RC-4**: source-linked `EXTRACTED_PROPOSITION` candidates.
- **Reader Core RC-5**: pre-admission relation candidates؛ لا contradiction adjudication.
- **source owner**: attribution التي تحفظ من قال proposition داخل المصدر؛ لا يجوز تحويلها تلقائياً إلى system belief.
- **proposition presentation category**: توصيف لكيفية تقديم proposition في المصدر، مثل factual assertion أو hypothesis؛ ليس truth label.
- **POSSIBLE_CONTRADICTION**: RC-5 candidate؛ لا يعني confirmed contradiction.
- **EXCEPTION**: RC-5 directional candidate يصف استثناءً محتملاً.
- **QUALIFICATION**: RC-5 directional candidate يصف قيداً/تخصيصاً محتملاً.
- **TENSION**: RC-5 candidate يصف توتراً يستحق الفحص.
- **Reader candidate**: مادة pre-admission؛ `Reader candidate != admitted evidence`.
- **contradiction candidate**: `contradiction candidate != confirmed contradiction`.
- **dedicated/full Reader Core**: capability غير مدعاة؛ bounded RC layers لا تعني نظام Reader كامل مستقل.
- **candidate discovery**: العثور/الترتيب؛ منفصل عن candidate adjudication.
- **funded delta**: عمل مستقبلي مؤهل فقط إذا كان خارج existing pre-agreement baseline ومسموحاً باتفاق التمويل.

## 💶 Funding vocabulary

```text
submitted / not selected / not awarded
budget change: none
€50,000 = planning context only
```

لا تعني `CURRENT` في localization وجود native-speaker editorial certification. ولا توجد security/legal/GDPR certification claim.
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
