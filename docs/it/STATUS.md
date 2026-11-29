<!-- translation-source: docs/STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/STATUS.md@e436577dc5ada4692e8fe399da861a44f800e2f1 -->
<!-- truthgate-v1-source: docs/STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: it -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

# 🇮🇹 Crystal — stato attuale

**Data dello stato:** 2026-08-15  
**Architecture checkpoint congelato:** `76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` — Reader Retrieval Typed Inspection Contract v1 / PR #392  
**RRTIC exact-head CI:** `31754798549` — 9/9 SUCCESS  
**RRTIC post-merge CI:** `31771677028` — 9/9 SUCCESS  
**Italian parity audit base:** `main@e436577dc5ada4692e8fe399da861a44f800e2f1`.

## TruthGate v1 — riesame dopo PR #440

Questa pagina D1 è stata riesaminata rispetto alla modifica materiale della policy inglese in `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a`. La policy TruthGate predefinita per `WORLD_FACT` è ora fissa e versionata: `DEFAULT_MIN_CONFIDENCE = 0.05`, `TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`. L’adattamento locale al processo resta telemetria/ricerca e non modifica silenziosamente l’autorità di admission predefinita. Questo chiarimento non attiva Reader/RAG/retrieval runtime o PostgreSQL/pgvector, non estende Canon e non trasferisce autorità a Titan. I precedenti source markers restano provenance storica.

> 📎 Le cifre runtime seguenti sono retained historical compatibility evidence, non il conteggio corrente dei test del repository.

```text
bbd816c09dd39a02e6de6c1014438490572f40f6
2078 passed / 13 skipped / 0 failed
9756 statements / 100.00% line coverage
```

## Current Reader position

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
nli_reader_runtime_filter = false
```

RC-1…RC-7 sono bounded Reader layers implementati. RC-8 è una decisione architecture/research completata. RC-9 è deterministic lexical PRE-ADMISSION discovery implementato. Comparator v1 e NLI neutral-filter v1 sono valutazioni congelate con failed gates. RRTIC-v1 è un typed-inspection architecture contract congelato senza runtime provider.

## Evidence chain

```text
RC-9 lexical discovery
        ↓
Evaluation Surface v2
        ↓
Comparator v1
recall recovered · discrimination FAIL
        ↓
NLI neutral-filter v1
discrimination improved · recall-safety FAIL
        ↓
post-NLI reassessment
relation-contract mismatch
        ↓
RRTIC-v1
architecture contract only
```

Control RC-9 K=5 conservato: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard-negative hits `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Comparator-v1 classification: `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`. NLI-v1 classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`.

## RRTIC-v1

RRTIC-v1 definisce le suspicion-only relation families `EQUIVALENCE_SUSPECT`, `RELATED_SUSPECT`, `CONTRADICTION_SUSPECT`, `QUALIFICATION_SUSPECT`, `TOPIC_ONLY_SUSPECT`, `UNKNOWN` e i qualifier states `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE`.

Il contratto non esegue model execution, filtering, reranking, identity decision, evidence admission, contradiction adjudication o Canon mutation.

## Authority boundaries

```text
coverage != comprehension proof
pass completion != comprehension proof
working-set coverage != comprehension proof
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
```

Guardian, TruthGate, TrustSnapshot e CanonicalView restano Authority/read surfaces distinte. Public `HTTP /ask`, `CLI ask` e `MCP search` restano read-only.

## Storage / grant / localization

SQLite resta ordinary active local-first. PostgreSQL/pgvector resta inattivo `active=false`; non esiste automatic backend switching.

NLnet resta **submitted / not selected / not awarded**; circa €50,000 è planning only; budget change none.

La parity italiana corrente è auditata contro `main@e436577dc5ada4692e8fe399da861a44f800e2f1`. Il vecchio source marker `a497b7d3cfbe59ca75b11d7449d5a728455b3130` resta provenance storica. Il lifecycle state corrente del repository va sempre risolto da GitHub live.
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


## Overlay di stato post-PR #519 (IN_PROGRESS)
La riconciliazione documentale italiana rispetto a `main@b663aa8eeb78569337b2353f0462fe230ea913cf` è **IN_PROGRESS** in un Draft PR separato; il reviewer check è pendente e non è stata eseguita una revisione di madrelingua. PR #519 è merged e Issue #504 è closed nel source checkpoint; le precedenti frasi che lo descrivono come aperto, proposto o non merged sono solo **provenance storica** e non stato corrente.

Il contratto corrente è limitato: SQLite schema v7 usa `fact_lineage(derived_fact_id, source_fact_id, created_at)` content-free e `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. La lineage nasce esclusivamente nel percorso authenticated curator supersede con conferma esplicita di esattamente una source; un normale conflict `SUPERSEDE` non dimostra causalità. La copertura di tutti i producer paths non è dimostrata e il supporto multi-source non è implementato. La continuazione/recovery bounded usa la lineage durevole L1 più i target ID legacy L3-only catturati; recovery non è new admission. La proiezione fisica L3 è separata e non è una distributed transaction.

Non si affermano cancellazione globale di backups/exports/coperture remote/provider/independent stores, distributed atomicity/exactly-once, automatic re-formation/re-ingest, GDPR/legal compliance o full producer coverage. PR #518 resta un Draft separato e confliggente con `erasure_cascade_targets(parent_id, derived_id)`; non va unito senza reviewed migration/unification. La discrepanza storica `142 passed + 3 scenario failures` resta **UNRESOLVED** e non è un nuovo test. Exact-main hosted run `46235582855` è **9/9 SUCCESS**, solo evidenza hosted preesistente, non un run locale di questa riconciliazione.

Restano distinti: retrieval != evidence; evidence != truth; physical L3 != strict Canon; implemented != activated; tested != authorized; lineage != admission; recovery != new admission.

## Riconciliazione post-#519 — bridge, standing e limiti residui

Questa è una sincronizzazione documentale **IN_PROGRESS** contro `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, mantenuta in un Draft PR separato e non ancora merged; non è una pubblicazione né una certificazione linguistica. PR #519 è merged e Issue #504 è closed nel checkpoint sorgente. L’exact-main hosted run `46235582855` ha **9/9 SUCCESS** ed è evidence hosted già disponibile per quel main, non un nuovo run locale di questa riconciliazione. La revisione human/native-speaker non è stata eseguita.

Il **Reader Product Bridge v0.1** e i bridge locali **UTF-8 text/Markdown** e **PDF** v0.1 sono componenti bounded post-V1 implementati e read-side (`#455`, `#457`, `#458`): preparano o eseguono un’ispezione Reader bounded fornita dal caller prima dell’admission. Non autorizzano esecuzione semantica/model, Evidence Admission, scritture Canon o uso production. Restano inoltre validi i boundary `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated` e `tested != authorized`.

Per la public factual answer grounding, un fatto `VERIFIED` può sostenere una risposta solo finché resta evidence replayable qualificante legata all’exact claim risolto dal `TrustSnapshot` corrente. `same fact_id != same claim`; evidence per `C1` non è evidence per `C2`; un verdict storico o un Receipt autentico da solo non prova la standing corrente; perdita di supporto non prova falsità. Questo è un read-authority condition, non una nuova admission e non riscrive ESM o decisioni storiche.

Nel contratto bounded di lifecycle, SQLite schema v7 usa la lineage content-free `fact_lineage(derived_fact_id, source_fact_id, created_at)` e `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. La lineage nasce solo nel percorso authenticated curator supersede supportato, dopo conferma esplicita di esattamente una source; un normale conflict `SUPERSEDE` non prova causalità e un fatto indipendente non acquisisce lineage retroattivamente. La recovery/cascade usa gli ID durevoli L1 e i target legacy L3-only catturati; recovery non è new admission, mentre la proiezione fisica L3 resta separata e retryable, non una distributed transaction.

La completezza della lineage su tutti i producer paths e la multi-source lineage non sono dimostrate. Non si affermano distributed atomicity/exactly-once, cancellazione globale di backup/export/copie remote/provider/independent stores, GDPR/legal compliance, auto re-formation o automatic re-ingest della conoscenza cancellata. PR #518 resta un Draft candidato separato con schema incompatibile `erasure_cascade_targets(parent_id, derived_id)` e non va unito senza migrazione/unificazione revisionata. La discrepanza storica indipendente `142 passed + 3 scenario failures` resta **UNRESOLVED**: nomi/log non sono disponibili e non è un nuovo run né è stata dichiarata refuted.
