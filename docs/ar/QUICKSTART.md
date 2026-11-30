<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

### الحالة الحالية بعد #519
`IN_PROGRESS` / reviewer check pending إلى حين اكتمال المراجعة اللغوية. #519 merged و#504 closed في المصدر الإنجليزي؛ أما `CURRENT`/hash القديمة فهي historical provenance فقط. لا native-speaker certification ولا RTL render للعربية. راجع [الحالة العربية](./STATUS.md) و[حدود التخزين والسلطة](./STORAGE_AND_AUTHORITY_BOUNDARIES.md).

### الحالة المصدرية الحالية وV1/post-V1

المصدر البرمجي الحالي هو `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: Crystal V1 مكتمل بنسبة `100%` وفي مرحلة `FREEZE / STABILITY`، وV1 P0/P1 يساويان `0 / 0`، ولا توجد automatic next milestone. يظل post-V1 bounded work و#519 صيانة محدودة لا تعيد فتح V1 ولا تمنح runtime أو schema أو authority جديدة. PR #519 مدمج وIssue #504 مغلق؛ أما المراجعة اللغوية لهذه المزامنة الوثائقية فحالتها `IN_PROGRESS`.

الدليل المستضاف الدقيق لهذا الـ main هو CI run `46235582855` بنتيجة `9/9 SUCCESS`؛ وهو evidence مستضاف موجود، وليس تشغيلًا محليًا جديدًا لهذه المهمة. لا تُدّعى native-speaker certification، ولم يُفحص Arabic RTL rendering. تبقى القاعدة: `retrieval != evidence`، `evidence != truth`، `physical L3 != strict Canon`، `implemented != activated`، `tested != authorized`، `lineage != admission`، و`recovery != new admission`.

### حدود #519 وIssue #504

في `main@b663aa8eeb78569337b2353f0462fe230ea913cf` أُغلق Issue #504 عبر PR #519 المدمج: SQLite schema v7 يحفظ lineage خالية من المحتوى، وجدول `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. لا تنشأ lineage إلا عبر authenticated curator path مع تأكيد صريح لمصدر واحد؛ وconflict `SUPERSEDE` العادي ليس إثباتًا للسببية. لا تثبت النتيجة اكتمال producer paths أو multi-source lineage. recovery ليست new admission، وإسقاط physical L3 منفصل وقابل لإعادة المحاولة؛ لا يُدّعى distributed atomicity/exactly-once أو حذف النسخ globalًا أو GDPR compliance أو automatic re-formation/re-ingest. يبقى Draft PR #518 منفصلًا وغير مدمج وبمخطط غير متوافق `erasure_cascade_targets(parent_id, derived_id)`. وتبقى نتيجة القبول التاريخية `142 passed + 3 scenario failures` في حالة `UNRESOLVED` ولم تُعد في هذه المهمة.


<!-- translation-source: docs/QUICKSTART.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- translation-status: CURRENT -->
<!-- d1-locale: ar -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# 🚀 البدء السريع مع Crystal

يشغّل هذا الدليل الأساس المحلي بلا تبعيات إلزامية، ويُدخل ادعاءً صريحاً، ثم يستعلم
عنه عبر حد القراءة فقط ويتحقق من Receipt.

## المتطلبات

- Python 3.11 أو 3.12؛
- Git؛
- موقع محلي للمستودع وبيانات SQLite.

لا يحتاج التشغيل الافتراضي إلى LLM أو مزود embeddings أو خدمة سحابية. تثبّت إضافات
التطوير والاختبار الحزم الاختيارية اللازمة لمجموعة الاختبارات الكاملة.

## 1. التثبيت

```bash
git clone https://github.com/velantrian/velantrim-exocortex-crystal.git
cd velantrim-exocortex-crystal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
```

في Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## 2. التحقق من المستودع

```bash
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

توجد نقطة التحقق الدقيقة والمقاييس المتوقعة في
[TEST_REPORT.md](../../TEST_REPORT.md)، ولا تُكرر هنا كمتطلبات قابلة للتغير.

## 3. اختيار التخزين المحلي الدائم

```bash
export VELANTRIM_L3_BACKEND=sqlite
export VELANTRIM_L3_PATH=./data/canon.db
```

PowerShell:

```powershell
$env:VELANTRIM_L3_BACKEND = "sqlite"
$env:VELANTRIM_L3_PATH = ".\data\canon.db"
```

يبقى SQLite ملف التشغيل المحلي العادي والنشط. أما PostgreSQL/pgvector فهو مسار
اختياري لاستيراد غير نشط والتحقق من التكافؤ، وتظل الوجهة `active=false`.

## 4. إدخال ادعاء صريح

```bash
velantrim ingest "Water boils at 100C at sea level"
```

`ingest` عملية كتابة. يدخل الادعاء الحالة التشغيلية ويمر عبر مسار القبول
Guardian/TruthGate المهيأ. لا يعني ذلك أن Crystal يثبت الحقيقة الموضوعية بشكل مستقل؛
فالقبول يعتمد على الأدلة والسياسة.

## 5. الاستعلام عبر حد القراءة فقط

```bash
velantrim ask "how does water behave"
```

يستخدم `ask` العام الدالة `core.query_pipeline.query()` ولا يجوز أن ينشئ أو يعدّل
حقائق L0/L1، أو يغيّر ESM، أو يكتب إلى L3، أو يشغّل outbox، أو يحفظ روابط الحلقات،
أو يهيئ fingerprint للـ embeddings لم يكن مضبوطاً، أو يخزن مرشحين مجهولين.

عندما لا يتوفر grounding قانوني صارم، يُتوقع رفض محدود. الرفض نتيجة صحيحة لحد الثقة
وليس بالضرورة خطأ تشغيل.

## 6. إنشاء Receipt والتحقق منه

```bash
velantrim receipt "how does water behave" > receipt.json
velantrim verify-receipt receipt.json
```

يختم Receipt الاستعلام والإجابة ومعرّفات الحقائق المستشهد بها داخل digest، ويمكنه
إعادة فحص الاستشهادات مقابل حالة الذاكرة الحالية. وهو يكشف العبث؛ أما توقيع HMAC
الاختياري فيحتاج مفتاح provenance محلياً.

## 7. تشغيل API الاختياري

```bash
pip install '.[api]'
velantrim-api
```

| الطريقة | المسار | الحد |
|---|---|---|
| `GET` | `/health` | liveness/readiness |
| `POST` | `/ingest` | مسار قبول/كتابة صريح |
| `POST` | `/ask` | استعلام صارم للقراءة فقط |
| `GET` | `/receipt?q=...` | استعلام مع Receipt |
| `POST` | `/verify-receipt` | إعادة تحقق Receipt |
| `GET` | `/evidence/{fact_id}` | عرض أدلة خاضع للسياسة |

يستخدم API أساس bearer-token، وليس نموذج تفويض multi-tenant إنتاجياً كاملاً.

## 8. تشغيل سطح فحص MCP

```bash
python -m core.mcp_server
```

يوفر MCP بحثاً للقراءة فقط، وتقارير ذاكرة، وتاريخ الحقائق، والبحث عن التعارضات،
والتحقق من Receipts. لا يوفّر أداة كتابة قانونية.

## أخطاء الحدود الشائعة

```text
ask / receipt / MCP search → read-only
explicit ingest            → admission-capable write path
```

- L3 الفيزيائي ليس Canon الصارم.
- confidence أو تكرار النسخ أو تشابه retrieval ليست أدلة مستقلة وحدها.
- نجاح الاستيراد أو التكافؤ ليس activation أو cutover أو اختيار backend.

## الوثائق التالية

- [README](../../README.md)
- [خريطة التوثيق](../DOCUMENTATION_MAP.md)
- [المعمارية](../ARCHITECTURE.md)
- [حالة التنفيذ](../IMPLEMENTATION_STATUS.md)
- [تقرير الاختبارات](../../TEST_REPORT.md)
- [سياسة الأمن](../../SECURITY.md)
