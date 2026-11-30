> **Post-519 reconciliation:** статус этого русского файла `IN_PROGRESS`; reviewer check pending. English source of truth: `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; старые `CURRENT`/source/hash markers сохранены только как historical checkpoint provenance. Native-speaker certification не выполнялась. RTL render не выполнялся; bidi/табличное направление не изменялось.
> **Merged #519 boundary:** SQLite schema v7 хранит content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` и `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage создаётся только на authenticated curator supersede path после явного подтверждения ровно одного source; ordinary conflict `SUPERSEDE` не доказывает causality. Bounded cascade continuation/recovery использует durable L1 lineage плюс captured legacy L3-only target IDs; recovery не является new admission. Producer-path completeness не доказана, multi-source не поддержан. Physical L3 projection отдельный и не distributed transaction. Не заявляются global-copy deletion (backups/exports/remote/provider/independent stores), distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance или полное producer coverage. PR #518 остаётся отдельным conflicting Draft с несовместимой same-name схемой `erasure_cascade_targets(parent_id, derived_id)`; объединение требует reviewed migration/unification.
> **Evidence/status:** historical discrepancy `142 passed + 3 scenario failures` остаётся `UNRESOLVED` и не является новым тестом; exact-main hosted CI `46235582855` — `9/9 SUCCESS`, ранее существовавшая hosted evidence. Сохраняются различия `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`.
<!-- translation-source: docs/GLOSSARY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->
<!-- translation-status: CURRENT -->
<!-- d4-locale: ru -->
<!-- rc6-translation-source: docs/GLOSSARY.md@ed96a88369f841bdb2ffd79ca020acef174685fc -->
<!-- rc7-translation-source: docs/GLOSSARY.md@ab3ad31c437647535030e371d58f456faf14017b -->
<!-- rc7-status: CURRENT -->
<!-- current-translation-source: main@9666781d390e3276a111cb5ee1735f6606a76283 -->
# 🇷🇺 Crystal Glossary

## Authority / storage

**physical L3** — multi-status physical graph/storage surface; physical presence не означает strict Canon membership.  
**strict Canon** — deny-dominant trusted read projection.  
**Guardian** — structural/safety admission boundary.  
**TruthGate** — policy admission boundary, не objective-truth oracle.  
**TrustSnapshot / CanonicalView** — trusted reconciliation/read surfaces.  
**`active=false`** — backend/import target не является ordinary active runtime.

## Reader Core

**Reader Core RC-1** — bounded evidence-linked source/session skeleton.  
**Reader Core RC-2** — source-version-bound caller-supplied Structural Document Map.  
**Reader Core RC-3** — explicit deterministic multi-pass ledger.  
**Reader Core RC-4** — source-linked PRE-ADMISSION proposition candidate registration.  
**Reader Core RC-5** — same-session/same-version explicit relation candidate registry.  
**Reader Core RC-6** — bounded working sets + caller-supplied `SUMMARY` with direct RC-4 leaf provenance.  
**Reader Core RC-7** — explicit cross-document candidate links across different document identities.  
**Reader Core RC-8** — completed retrieval architecture/research decision.  
**Reader Core RC-9** — implemented deterministic offline BM25 PRE-ADMISSION candidate discovery.  
**Dedicated/full Reader Core** — wider autonomous semantic Reader; not implemented (`dedicated_reader_core=false`).

## RC-4 / RC-5 vocabulary

**`EXTRACTED_PROPOSITION`** — RC-4 fidelity class; not a verified fact.  
**source owner** — explicit author/speaker/reported-source attribution.  
**proposition presentation category** — source presentation category, not Crystal verification.  
**`POSSIBLE_CONTRADICTION`** — symmetric RC-5 suspicion, not confirmed contradiction.  
**`EXCEPTION`** — directional RC-5 limiter.  
**`QUALIFICATION`** — directional RC-5 refinement.  
**`TENSION`** — symmetric tension candidate.  
**relation rationale** — explicit caller reason, audit context, not truth proof.

RC-7 kinds: `SUPPORTS`, `CONTRADICTS`, `ELABORATES`, `REFERENCES`, `DEFINES`, `EXAMPLE_OF`, `PREREQUISITE_FOR`, `SAME_TOPIC`, `POSSIBLE_SAME_CLAIM`.

**inspection basis** — descriptive caller metadata, not numeric similarity/confidence/identity score.  
**cross-document link provenance** — exact two-sided session/candidate/pass/node/source/locator provenance.

## Retrieval / evaluation

**RC-9 lexical candidate discovery** — deterministic in-memory BM25 ranking over Reader proposition snapshot; produces inspection candidates, not evidence verdicts.  
**Evaluation Surface v2** — frozen judged adversarial retrieval surface.  
**Comparator v1** — pinned multilingual semantic comparator; recall recovered, discrimination gate failed.  
**NLI neutral-filter v1** — preregistered bidirectional filter; discrimination improved, useful-recall safety failed.

`LEXICAL_BASELINE_EXPOSES_MEASURED_GAP` — RC-9 retained classification.  
`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` — Comparator v1 classification.  
`NLI_NEUTRAL_FILTER_GATE_FAILED` — NLI v1 classification.

## RRTIC-v1

**Reader Retrieval Typed Inspection Contract v1** — frozen architecture-only typed inspection contract after relation-contract mismatch reassessment.

Relation families: `EQUIVALENCE_SUSPECT`, `RELATED_SUSPECT`, `CONTRADICTION_SUSPECT`, `QUALIFICATION_SUSPECT`, `TOPIC_ONLY_SUSPECT`, `UNKNOWN`.

Qualifier dimensions cover entity/predicate binding, argument roles, polarity, modality/quantifier, temporal/version, jurisdiction, condition direction, units/thresholds and attribution/causality. State: `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE`.

RRTIC-v1 is not a model, reranker, truth engine, accept/reject policy or runtime provider.

## Critical distinctions

```text
coverage != comprehension proof
pass completion != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
retrieval match != evidence
similarity != identity
ranking != epistemic authority
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
```

Historical RC-7 compatibility:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

## Grant / localization

**Funded delta** — new measurable work beyond verified pre-agreement baseline; existing merged work cannot be budgeted again.  
**NLnet state** — **submitted / not selected / not awarded**. Approximately **€50,000** planning only; **budget change: none**; award remains **not awarded**.
**`CURRENT` translation** — current against its explicit source marker, while older markers may remain immutable provenance.  
**`REFRESH_NEEDED` translation** — rich translation known to lag governing English semantics.  
**Native-speaker editorial certification** — independent human language-quality review; not implied by translation existence.

Historical RC-7 Russian source: `main@ab3ad31c437647535030e371d58f456faf14017b`. Current Russian refresh source: `main@9666781d390e3276a111cb5ee1735f6606a76283`.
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
