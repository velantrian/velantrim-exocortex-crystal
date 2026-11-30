> **Post-519 reconciliation:** статус этого русского файла `IN_PROGRESS`; reviewer check pending. English source of truth: `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; старые `CURRENT`/source/hash markers сохранены только как historical checkpoint provenance. Native-speaker certification не выполнялась. RTL render не выполнялся; bidi/табличное направление не изменялось.
> **Merged #519 boundary:** SQLite schema v7 хранит content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage создаётся только на authenticated curator supersede path после явного подтверждения ровно одного source; ordinary conflict `SUPERSEDE` не доказывает causality. Bounded cascade continuation/recovery использует durable L1 lineage плюс captured legacy L3-only target IDs; recovery не является new admission. Producer-path completeness не доказана, multi-source не поддержан. Physical L3 projection отдельный и не distributed transaction. Не заявляются global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance или полное producer coverage. PR #518 остаётся отдельным conflicting Draft с несовместимой same-name схемой `erasure_cascade_targets(parent_id, derived_id)`; объединение требует reviewed migration/unification.
> **Evidence/status:** historical discrepancy `142 passed + 3 scenario failures` остаётся `UNRESOLVED` и не является новым тестом; exact-main hosted CI `46235582855` — `9/9 SUCCESS`, ранее существовавшая hosted evidence. Сохраняются различия `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-status: CURRENT -->
<!-- d4-locale: ru -->
<!-- rc6-translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@ed96a88369f841bdb2ffd79ca020acef174685fc -->
<!-- rc7-translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@ab3ad31c437647535030e371d58f456faf14017b -->
<!-- rc7-status: CURRENT -->
<!-- current-translation-source: main@9666781d390e3276a111cb5ee1735f6606a76283 -->
# 🇷🇺 Crystal — Grant / Governance Overview

## 🎓 Funding truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

NLnet остаётся **submitted / not selected / not awarded**. Приблизительно **€50,000** — planning/transparency context only, не approved budget, grant award или payment commitment.

## 🧬 Existing baseline

```text
RC-1 = bounded source/session skeleton
RC-2 = bounded structural map
RC-3 = bounded pass mechanics
RC-4 = bounded proposition candidates
RC-5 = bounded relation candidates
RC-6 = bounded long-context working sets
RC-7 = explicit cross-document candidates
RC-8 = completed architecture/research decision
RC-9 = implemented lexical PRE-ADMISSION discovery
```

Comparator v1, NLI neutral-filter v1 и RRTIC-v1 также являются existing pre-agreement research/architecture history. Они не могут позже быть relabeled как newly funded runtime delivery.

```text
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core = false
semantic_hybrid_reader_runtime = false
rrtic_runtime_authorization = false
```

## Evidence / authority boundary

Retained RC-9 historical control: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard-negative hits `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Comparator v1 recovered useful recall but failed hard-negative discrimination. NLI neutral-filter v1 improved discrimination but failed useful-recall safety. RRTIC-v1 freezes a typed inspection contract after relation-contract mismatch reassessment.

```text
physical L3 != strict Canon
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
```

Historical RC-7 compatibility remains:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite ordinary active local-first. PostgreSQL/pgvector remains inactive `active=false`; import/equivalence does not mean activation or funded runtime delivery.

## Future funded delta

Only work genuinely absent at agreement time and separately measurable may become future funded delta. Possible categories can include reproducible release/audit evidence, source-span/replay improvements, larger evaluation fixtures, operational storage lifecycle proof, reviewer-facing evidence tooling, accessibility/localization, or separately authorized retrieval experiments under preregistered gates.

Already merged RC-1…RC-9 / Comparator / NLI / RRTIC history cannot be budgeted twice.

## Governance

Significant architecture/invariant changes begin with issue/RFC and require executable evidence, current docs and exact CI. Presentation may improve clarity, but cannot create capability, authority or funding state.

## Localization provenance

Historical Russian RC-7 source: `main@ab3ad31c437647535030e371d58f456faf14017b`. Current Russian refresh source: `main@9666781d390e3276a111cb5ee1735f6606a76283`. Other eight languages are not updated by Issue #410.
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
