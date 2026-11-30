> **Post-519 reconciliation:** статус этого русского файла `IN_PROGRESS`; reviewer check pending. English source of truth: `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; старые `CURRENT`/source/hash markers сохранены только как historical checkpoint provenance. Native-speaker certification не выполнялась. RTL render не выполнялся; bidi/табличное направление не изменялось.
> **Merged #519 boundary:** SQLite schema v7 хранит content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage создаётся только на authenticated curator supersede path после явного подтверждения ровно одного source; ordinary conflict `SUPERSEDE` не доказывает causality. Bounded cascade continuation/recovery использует durable L1 lineage плюс captured legacy L3-only target IDs; recovery не является new admission. Producer-path completeness не доказана, multi-source не поддержан. Physical L3 projection отдельный и не distributed transaction. Не заявляются global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance или полное producer coverage. PR #518 остаётся отдельным conflicting Draft с несовместимой same-name схемой `erasure_cascade_targets(parent_id, derived_id)`; объединение требует reviewed migration/unification.
> **Evidence/status:** historical discrepancy `142 passed + 3 scenario failures` остаётся `UNRESOLVED` и не является новым тестом; exact-main hosted CI `46235582855` — `9/9 SUCCESS`, ранее существовавшая hosted evidence. Сохраняются различия `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: ru -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Границы безопасности, приватности и отказов

**Источник:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`  
Этот документ — локализованная обзорная поверхность. Он не заменяет тесты, security review,
юридическую оценку или подробные английские контракты.

## Эпистемическая безопасность

```text
physical L3 storage != strict Canon
retrieval score      != evidence
model output         != verified world fact
migration bundle     != claim evidence
successful import    != backend activation
```

Guardian и TruthGate остаются admission boundaries. Публичные query surfaces read-only;
explicit ingest — отдельная запись. Curator override должен быть явным, атрибутированным
и аудируемым. Crystal не гарантирует истину или отсутствие галлюцинаций: измеримая цель —
блокировать, маркировать, отказывать или делать неподтверждённое состояние аудируемым.

## Локальная граница доверия

У default installation нет обязательного cloud, LLM, telemetry или analytics. Обычный
активный профиль — SQLite. Durable `auto` может выбрать optional LadybugDB или SQLite и
фиксирует выбор; ephemeral Mock — только явный dev/test state. PostgreSQL/pgvector не является
обычным runtime backend и остаётся operator-only inactive target с `active=false`.

## Данные и расширение границы

Система может хранить claims, metadata, source/provenance, epistemic state, graph nodes/edges,
restrictions, erasure/audit records, receipts, outbox state, migration bundles, backups и
exports. Local-first не делает персональные данные безвредными.

Данные выходят за локальную границу только при явном включении Anthropic, remote Neo4j,
Wikidata, Redis, PostgreSQL migration, wider HTTP API либо при копировании backup/export.
Sentence-transformers может скачать weights при первом использовании, но inference локален.

## Encryption и secrets

`VELANTRIM_ENCRYPTION_KEY` защищает выбранные поля L1; защита выключена по умолчанию и не
охватывает автоматически все L3, backups, exports, receipts, logs и temporary files.
Требуются host disk encryption и key management по уровню чувствительности.

Secrets и credential-bearing connection strings не должны попадать в profiles, bundles,
receipts, application logs, public issues или Notion.

## API и deployment

Документированный API baseline использует authentication и loopback binding. Перед внешним
доступом необходимы TLS, проверенная authentication, least privilege, secret rotation,
resource limits, monitoring, incident handling и проверенные backup/restore/deletion.
Production IdP, полная multi-tenancy и security certification не заявлены.

## Privacy operations

Есть инженерные механизмы access/export, rectification/supersession, restriction, erasure
и record of processing. Это не legal/GDPR certification. Erasure активного store не удаляет
автоматически backups, bundles, operator copies, remote systems, provider data, logs или
receipts — для копий нужна отдельная политика.

## Матрица безопасных отказов

| Класс | Ожидаемое поведение |
|---|---|
| Unsupported claim | block, label или bounded refusal |
| Read-only mutation | reject / no state change |
| Profile conflict | fail до backend cache |
| Optional dependency absent | явная ограниченная ошибка, без скрытого Mock fallback |
| Import failure | rollback, target остаётся `active=false` |
| Evidence mismatch | verification failure |
| Receipt/audit tampering | digest/hash-chain failure |
| Oversized migration | fail closed по лимитам |
| Network exposure | только явная authenticated operator configuration |
| Erasure copy survives | отдельный inventory и deletion process |

## Явные non-claims

Crystal не является security/legal/GDPR certification, доказательством arbitrary scale,
активным PostgreSQL runtime, системой automatic migration, гарантией perfect truth,
AGI/сознанием или доказательством присуждённого NLnet grant.

Подробности: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md),
[GDPR](../../GDPR.md), [Failure Modes](../FAILURE_MODES.md) и
[английский summary](../SAFETY_PRIVACY_AND_FAILURES.md).

<!-- post-v1-parity-audit: 2026-11-27; code-base: 78088e029b86d8f923178d19e9cecabd650a4f61; english-doc-source: 90f423b53ffdc364680a5e49b9ffa70e853413f9 -->
## 🧩 Дополнения после V1

Reader Product Bridge v0.1 и локальные источники UTF-8 (TXT/Markdown) и PDF v0.1 реализованы (#455, #457, #458). Это ограниченные компоненты чтения до допуска: они не разрешают семантическое выполнение моделей, допуск свидетельств, запись в Canon или production.

Для обоснования публичного фактического ответа `VERIFIED` требует актуального пригодного к воспроизведению свидетельства, привязанного к точному утверждению, разрешённому `TrustSnapshot` (#464). Совпадение ID, прежний вердикт или квитанция недостаточны; потеря поддержки не доказывает ложность. Исторические решения не переписываются.

#507/#505 сверяет L0 с общей SQLite L1 при каждом `get_fact()`; #512 изолирует возвращаемые данные глубоким копированием и закрывает соединение при ошибке схемы; #513 отклоняет обычный повторный ingest уже restricted-записи до записи; #511 проверяет tombstone перед разрешением результата канонического поиска. Это ограниченные исправления: начатые ранее чтения, гонка ограничения и записи, другие пути, восстановление и независимые копии не покрыты полностью. Это была историческая pre-#519 формулировка; текущий merged contract #519 ограничен durable L1 lineage и captured legacy L3-only target IDs, не доказывает полноту producer paths и не поддерживает multi-source lineage. Завершение V1 и зелёный CI не доказывают отсутствие дефектов, юридическое соответствие или production-авторизацию.

[Английский источник](../SAFETY_PRIVACY_AND_FAILURES.md)

## Синхронизация после PR #519 (документационный Draft)

Этот русский документ синхронизирован с merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: PR #519 merged, Issue #504 CLOSED. Редакторская проверка документации продолжается (`IN_PROGRESS`). Проверка носителями языка и проверка отображения арабского текста справа налево ещё не выполнены. Hosted main CI run `46235582855` с `9/9 SUCCESS` — предоставленное evidence для exact main, а не прогон этой локальной работы.

Merged contract ограничен SQLite schema v7: content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage возникает только через явно подтверждённую одноисточниковую связь на соответствующем authenticated curator path. Обычный conflict `SUPERSEDE` сам по себе причинность не доказывает; полнота lineage по producer paths и multi-source lineage не доказаны. Recovery не является новой admission, а physical L3 projection остаётся отдельной операцией.

Не следует заявлять глобальное удаление копий/backup/export/remote/provider data, distributed atomicity/exactly-once, auto re-formation или automatic re-ingest erased knowledge, GDPR compliance либо иные юридические гарантии. PR #518 остаётся отдельным Draft-кандидатом с несовместимой схемой `erasure_cascade_targets(parent_id, derived_id)` и не объединяется без reviewed migration/unification. PR #506 — предложенное документационное изменение, не merged. Историческое независимое acceptance-сообщение `142 passed + 3 scenario failures` остаётся `UNRESOLVED`; названия и логи неизвестны, поэтому оно не объявляется новым запуском или refuted.
