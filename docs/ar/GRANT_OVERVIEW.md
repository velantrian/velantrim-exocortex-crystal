<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

### الحالة الحالية بعد #519
`IN_PROGRESS` / reviewer check pending إلى حين اكتمال المراجعة اللغوية. #519 merged و#504 closed في المصدر الإنجليزي؛ أما `CURRENT`/hash القديمة فهي historical provenance فقط. لا native-speaker certification ولا RTL render للعربية. راجع [الحالة العربية](./STATUS.md) و[حدود التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md).

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما المراجعة اللغوية لهذه المزامنة الوثائقية فحالتها `IN_PROGRESS`.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

### حدود #519 وIssue #504

في `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أُغلق Issue #504 عبر PR #519 المدمج: SQLite schema v7 يحفظ lineage خالية من المحتوى، وجدول `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تنشأ lineage إلا عبر authenticated curator path مع تأكيد صريح لمصدر واحد؛ وconflict `SUPERSEDE` العادي ليس إثباتًا للسببية. لا تثبت النتيجة اكتمال producer paths أو multi-source lineage. recovery ليست new admission، وإسقاط physical L3 منفصل وقابل لإعادة المحاولة؛ لا يُدّعى distributed atomicity/exactly-once أو حذف النسخ globalًا أو GDPR compliance أو automatic re-formation/re-ingest. يبقى Draft PR #518 منفصلًا وغير مدمج وبمخطط غير متوافق `erasure_cascade_targets(parent_id, derived_id)`. وتبقى نتيجة القبول التاريخية `142 passed + 3 scenario failures` في حالة `UNRESOLVED` ولم تُعد في هذه المهمة.


<!-- translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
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
# نظرة عامة على المشروع والمنحة والحوكمة

Crystal هو مشروع local-first للذاكرة والأدلة وحدود القرار في أنظمة AI القابلة للتدقيق. التمويل لا يغير حدود السلطة ولا يحول retrieval أو Reader candidates إلى evidence.

## 💶 Funding truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

الحالة المختصرة الدقيقة: **submitted / not selected / not awarded**. مبلغ **€50,000** تقريباً هو planning/transparency context فقط؛ ليس approved budget أو award أو payment commitment.

أي عمل merged قبل اتفاق تمويل يبقى existing baseline ولا يجوز إعادة احتسابه funded delta لاحقاً.

## 📖 Reader baseline

RC-1 وRC-2 وRC-3 وRC-4 وRC-5 bounded implemented؛ RC-6/RC-7 مدمجان؛ RC-9 deterministic lexical PRE-ADMISSION candidate discovery implemented. هذا لا يعني dedicated/full Reader Core.

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
```

Comparator v1 وNLI neutral-filter v1 frozen gate failures؛ RRTIC-v1 architecture contract only. لا runtime authorization لأي منها.

## 🛡️ Governance boundaries

```text
physical L3 != strict Canon
retrieval score != evidence
model output != source truth
migration proof != claim proof
import success != activation
candidate discovery != candidate adjudication
```

SQLite ordinary local-first active. PostgreSQL/pgvector optional inactive target مع `active=false`.

Guardian وTruthGate وTrustSnapshot وCanonicalView تبقى authority boundaries. لا يملك Reader أو retrieval أو grant scope سلطة تجاوزها.

## 🚫 ما لا ندعيه

- `dedicated_reader_core=false`؛
- لا active PostgreSQL normal runtime؛
- لا automatic truth verification؛
- لا automatic contradiction adjudication؛
- لا security/legal/GDPR certification؛
- لا native-speaker editorial certification؛
- لا grant award.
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
