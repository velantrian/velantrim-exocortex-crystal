<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

> **حالة reconciliation الحالية:** `IN_PROGRESS` في Draft PR منفصل غير مدمج؛ فحص المراجع الأصليين والتحقق البشري/اللغوي ما زال pending. marker و`CURRENT`/SHA القديمة أدناه provenance تاريخية فقط، ولا تمثل freshness حالية. لم يُنفّذ RTL render للعربية، ولا تُدّعى native-speaker certification.



### الحالة الحالية بعد #519
`IN_PROGRESS` / reviewer check pending في Draft PR غير مدمج. #519 merged و#504 closed في المصدر الإنجليزي؛ أما `CURRENT`/hash القديمة فهي historical provenance فقط. لا native-speaker certification ولا RTL render للعربية. راجع [الحالة العربية](./STATUS.md) و[حدود التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md).

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما هذه المزامنة الوثائقية فهي Draft PR منفصل `IN_PROGRESS` وغير مدمج.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

### حدود #519 وIssue #504

في `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أُغلق Issue #504 عبر PR #519 المدمج: SQLite schema v7 يحفظ lineage خالية من المحتوى، وجدول `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تنشأ lineage إلا عبر authenticated curator path مع تأكيد صريح لمصدر واحد؛ وconflict `SUPERSEDE` العادي ليس إثباتًا للسببية. لا تثبت النتيجة اكتمال producer paths أو multi-source lineage. recovery ليست new admission، وإسقاط physical L3 منفصل وقابل لإعادة المحاولة؛ لا يُدّعى distributed atomicity/exactly-once أو حذف النسخ globalًا أو GDPR compliance أو automatic re-formation/re-ingest. يبقى Draft PR #518 منفصلًا وغير مدمج وبمخطط غير متوافق `erasure_cascade_targets(parent_id, derived_id)`. وتبقى نتيجة القبول التاريخية `142 passed + 3 scenario failures` في حالة `UNRESOLVED` ولم تُعد في هذه المهمة.


<!-- translation-source: docs/EXTENDED_REFERENCE_POLICY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- d5-locale: ar -->
<!-- translation-status: CURRENT -->
<!-- d5-boundary: physical-l3-not-strict-canon -->
<!-- d5-boundary: retrieval-score-not-evidence -->
<!-- d5-boundary: model-output-not-source-truth -->
<!-- d5-boundary: migration-proof-not-claim-proof -->
<!-- d5-nonclaim: import-is-not-activation -->
<!-- d5-nonclaim: nlnet-not-awarded -->
<!-- d5-nonclaim: security-legal-gdpr-not-certified -->
<!-- d5-nonclaim: native-speaker-editorial-not-certified -->
<!-- d5-reader: rc1-skeleton-implemented -->
<!-- d5-reader: rc2-structural-map-implemented -->
<!-- d5-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d5-reader: rc4-proposition-extraction-implemented -->
<!-- d5-reader: rc5-relation-candidates-implemented -->
<!-- d5-nonclaim: dedicated-reader-core-not-implemented -->
# دليل المراجع الموسعة — Arabic IN_PROGRESS / reviewer check pending

هذا الدليل يربط القارئ العربي بالمراجع الإنجليزية التفصيلية من دون تحويل الترجمة إلى مصدر سلطة مستقل. حالات التوثيق القديمة (`CURRENT` و`REFRESH_NEEDED` و`RETIRED` و`ENGLISH_ONLY_BY_DESIGN`) محفوظة كـ historical provenance؛ حالة هذه reconciliation هي `IN_PROGRESS`.

## 🧠 Reader boundary

RC-1…RC-5 bounded implemented، كما أن RC-6/RC-7 مدمجان وRC-9 lexical PRE-ADMISSION discovery implemented. لكن dedicated/full Reader Core غير مدعى.

```text
coverage != comprehension proof
pass completion != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
```

RC-5 vocabulary المحتفظ بها:

```text
POSSIBLE_CONTRADICTION
EXCEPTION
QUALIFICATION
TENSION
```

هذه relation candidates inspection artifacts؛ لا تمنح evidence admission أو truth authority.

## 🛡️ Authority / storage boundaries

```text
physical L3 != strict Canon
retrieval score != evidence
model output != source truth
migration proof != claim proof
import success != activation
SQLite = ordinary active local-first
PostgreSQL/pgvector = inactive target
active=false
```

Public query يمر عبر `core.query_pipeline.query()` كـ read-only canonical projection.

## 🧪 Evaluation boundaries

Comparator v1: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`.  
NLI neutral-filter v1: `NLI_NEUTRAL_FILTER_GATE_FAILED`.  
RRTIC-v1: typed inspection architecture contract؛ runtime authorization false.

لا يتحول similarity أو NLI أو RRTIC suspicion إلى proposition identity أو admitted evidence أو adjudication تلقائياً.

## 💶 Grant truth

```text
programme: NLnet NGI0 Commons Fund
submitted / not selected / not awarded
€50,000 = planning context only
budget change: none
```

لا approved-budget claim ولا security/legal/GDPR certification ولا native-speaker editorial certification.

## 🌍 Localization state

Arabic D1/D3/D4/D5 surfaces موروثة من milestone سابق؛ حالتها الحالية في هذا overlay هي `IN_PROGRESS` / reviewer check pending. حالة `REFRESH_NEEDED` تظل جزءاً من localization-state vocabulary ومن historical compatibility records ولا يجوز حذفها من policy أو history لمجرد أن Arabic تقدم إلى current.

## 📚 المراجع الحاكمة

- [Extended Reference Policy](../EXTENDED_REFERENCE_POLICY.md)
- [Documentation Map](../DOCUMENTATION_MAP.md)
- [Current English Status](../STATUS.md)
- [Architecture Overview](../ARCHITECTURE_OVERVIEW.md)
- [Storage and Authority Boundaries](../STORAGE_AND_AUTHORITY_BOUNDARIES.md)
- [Localization Policy](../LOCALIZATION_POLICY.md)
- [Translation Status](../TRANSLATION_STATUS.md)
- [Security](../../SECURITY.md)
- [Privacy](../../PRIVACY.md)
- [GDPR](../../GDPR.md)
- [Archive](../archive/README.md)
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
