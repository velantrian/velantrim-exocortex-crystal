> **Post-519 reconciliation:** статус этого русского файла `IN_PROGRESS`; reviewer check pending. English source of truth: `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; старые `CURRENT`/source/hash markers сохранены только как historical checkpoint provenance. Native-speaker certification не выполнялась. RTL render не выполнялся; bidi/табличное направление не изменялось.
> **Merged #519 boundary:** SQLite schema v7 хранит content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage создаётся только на authenticated curator supersede path после явного подтверждения ровно одного source; ordinary conflict `SUPERSEDE` не доказывает causality. Bounded cascade continuation/recovery использует durable L1 lineage плюс captured legacy L3-only target IDs; recovery не является new admission. Producer-path completeness не доказана, multi-source не поддержан. Physical L3 projection отдельный и не distributed transaction. Не заявляются global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance или полное producer coverage. PR #518 остаётся отдельным conflicting Draft с несовместимой same-name схемой `erasure_cascade_targets(parent_id, derived_id)`; объединение требует reviewed migration/unification.
> **Evidence/status:** historical discrepancy `142 passed + 3 scenario failures` остаётся `UNRESOLVED` и не является новым тестом; exact-main hosted CI `46235582855` — `9/9 SUCCESS`, ранее существовавшая hosted evidence. Сохраняются различия `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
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
<!-- rc6-localization-index-source: main@ed96a88369f841bdb2ffd79ca020acef174685fc -->
<!-- rc6-status: CURRENT -->
<!-- rc7-localization-index-source: main@ab3ad31c437647535030e371d58f456faf14017b -->
<!-- rc7-status: CURRENT -->
<!-- current-russian-parity-source: main@9666781d390e3276a111cb5ee1735f6606a76283 -->
<!-- current-english-readme-source: main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883 -->
# 🇷🇺 Русская документация Crystal

Исторический checkpoint ранее обновлял русский public/localized пакет до **post-RC-9 / post-NLI / RRTIC-v1** public architecture truth; текущая post-519 reconciliation остаётся `IN_PROGRESS`, reviewer check pending. English остаётся primary source и conflict resolver; machine/evidence truth разрешается из live GitHub, `docs/ai/**`, implementation manifest, exact tests и CI.

## 🧭 Маршрутизация

```text
👤 Human
README.ru.md
   ↓
docs/ru/README.md
   ↓
ARCHITECTURE_OVERVIEW.md
   ↓
STATUS.md + IMPLEMENTATION_STATUS.md

🤖 AI / automated auditor
docs/ai/README.md
   ↓
AGENTS.md
   ↓
docs/status/implementation-manifest.json
   ↓
English authoritative contracts / tests / exact CI
```

## 📊 Current Reader truth

```text
RC-1…RC-7            = implemented bounded layers
RC-8                  = completed architecture/research decision
RC-9                  = implemented lexical PRE-ADMISSION discovery
Comparator v1         = frozen evaluation / gate FAIL
NLI neutral-filter v1 = frozen evaluation / gate FAIL
RRTIC-v1              = frozen architecture contract only
semantic runtime      = not authorized
dedicated Reader      = not implemented
```

```text
reader_core_rc1_skeleton = true
reader_core_rc2_structural_map = true
reader_core_rc3_multi_pass_mechanics = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates = true
reader_core_rc6_long_context_strategy = true
reader_core_rc7_cross_document_links = true
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core = false
semantic_hybrid_reader_runtime = false
rrtic_runtime_authorization = false
```

## 📚 Русские surfaces

| Группа | Документ | Статус |
|---|---|---|
| Root | [README.ru.md](../../README.ru.md) | current human-first presentation |
| D1 | [Quick Start](./QUICKSTART.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Status](./STATUS.md) | current post-RRTIC parity |
| D1 | [Implementation Status](./IMPLEMENTATION_STATUS.md) | current post-RRTIC parity |
| D2 | [Reviewer Guide](./REVIEWER_GUIDE.md) | IN_PROGRESS; reviewer check pending |
| D2 | [Safety/Privacy/Failures](./SAFETY_PRIVACY_AND_FAILURES.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Architecture Overview](./ARCHITECTURE_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Storage/Authority](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Grant Overview](./GRANT_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Glossary](./GLOSSARY.md) | IN_PROGRESS; reviewer check pending |
| D5 | [Extended Reference Guide](./EXTENDED_REFERENCE_GUIDE.md) | IN_PROGRESS; reviewer check pending |

## 🛡 Authority firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

Historical RC-7 compatibility literals remain:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite ordinary active local-first. PostgreSQL/pgvector Reader inactive `active=false`. NLnet **submitted / not selected / not awarded**; ~€50,000 planning only.

## 📎 Localization provenance

RC-5 source `51c205fe048fd69d39fcd47b43e042a50de432bc`, RC-6 `ed96a88369f841bdb2ffd79ca020acef174685fc` и RC-7 `ab3ad31c437647535030e371d58f456faf14017b` сохраняются как immutable audit evidence. Они больше не означают, что текущий русский package останавливается на RC-7.

Current Russian parity refresh audit source: `main@9666781d390e3276a111cb5ee1735f6606a76283`. Human-first English README source: `main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883`.

Восемь других Reader-dependent locale packs не обновлены этим milestone и остаются `REFRESH_NEEDED` там, где это записано ledger.

## 🌍 Localization navigation

- [Localization policy](../LOCALIZATION_POLICY.md)
- [Translation status](../TRANSLATION_STATUS.md)

Эти два документа определяют source checkpoint semantics и не позволяют историческому `CURRENT` автоматически означать parity с более новым English source.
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

## Синхронизация после PR #519 (документационный Draft)

Этот русский документ синхронизирован с merged `main@b663aa8eeb78569337b2353f0462fe230ea913cf`: PR #519 merged, Issue #504 CLOSED. Редакторская проверка документации продолжается (`IN_PROGRESS`). Проверка носителями языка и проверка отображения арабского текста справа налево ещё не выполнены. Hosted main CI run `46235582855` с `9/9 SUCCESS` — предоставленное evidence для exact main, а не прогон этой локальной работы.

Merged contract ограничен SQLite schema v7: content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage возникает только через явно подтверждённую одноисточниковую связь на соответствующем authenticated curator path. Обычный conflict `SUPERSEDE` сам по себе причинность не доказывает; полнота lineage по producer paths и multi-source lineage не доказаны. Recovery не является новой admission, а physical L3 projection остаётся отдельной операцией.

Не следует заявлять глобальное удаление копий/backup/export/remote/provider data, distributed atomicity/exactly-once, auto re-formation или automatic re-ingest erased knowledge, GDPR compliance либо иные юридические гарантии. PR #518 остаётся отдельным Draft-кандидатом с несовместимой схемой `erasure_cascade_targets(parent_id, derived_id)` и не объединяется без reviewed migration/unification. PR #506 — предложенное документационное изменение, не merged. Историческое независимое acceptance-сообщение `142 passed + 3 scenario failures` остаётся `UNRESOLVED`; названия и логи неизвестны, поэтому оно не объявляется новым запуском или refuted.
