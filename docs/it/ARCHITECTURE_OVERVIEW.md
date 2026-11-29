<!-- translation-source: docs/ARCHITECTURE_OVERVIEW.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/ARCHITECTURE_OVERVIEW.md@208f1c772ee3a112cb803d2413c120bef23adb05 -->
<!-- current-translation-source: docs/ARCHITECTURE_OVERVIEW.md@e436577dc5ada4692e8fe399da861a44f800e2f1 -->
<!-- d3-locale: it -->
<!-- d3-boundary: physical-l3-not-strict-canon -->
<!-- d3-boundary: public-query-read-only -->
<!-- d3-boundary: postgresql-active=false -->
<!-- d3-nonclaim: import-is-not-activation -->
<!-- d3-nonclaim: nlnet-not-awarded -->
<!-- d3-reader: rc1-skeleton-implemented -->
<!-- d3-reader: rc2-structural-map-implemented -->
<!-- d3-reader: rc3-multi-pass-mechanics-implemented -->
<!-- d3-reader: rc4-proposition-extraction-implemented -->
<!-- d3-reader: rc5-relation-candidates-implemented -->
<!-- d3-nonclaim: dedicated-reader-core-not-implemented -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

# 🇮🇹 Crystal — panoramica dell’architettura

**Authority:** codice merged, exact CI, `docs/ai/CURRENT_STATE.md` e implementation manifest restano la verità tecnica. Questa traduzione non crea Authority propria.

## Architettura

```text
exact source/document identity
→ RC-1 source/session
→ RC-2 structure
→ RC-3 passes
→ RC-4 EXTRACTED_PROPOSITION
→ RC-5 relation candidates
→ RC-6 bounded working sets / SUMMARY
→ RC-7 explicit cross-document candidate links
→ RC-9 lexical PRE-ADMISSION discovery
→ RRTIC-v1 typed inspection contract (architecture only)
→ evidence/admission boundary
→ Guardian → TruthGate
→ physical L3 → TrustSnapshot → CanonicalView
→ strict Canon read projection
```

`core.query_pipeline.query()` resta il public read-only path.

## Reader Capability Map

| Layer | Stato | Boundary |
|---|---|---|
| RC-1 | implemented | source/session identity |
| RC-2 | implemented | structure, not truth |
| RC-3 | implemented | explicit pass mechanics |
| RC-4 | implemented | proposition candidate, not evidence |
| RC-5 | implemented | relation suspicion |
| RC-6 | implemented | bounded context + caller SUMMARY |
| RC-7 | implemented | cross-document comparison candidates |
| RC-8 | research complete | retrieval/evaluation decision |
| RC-9 | implemented | deterministic BM25 candidate discovery |
| Comparator v1 | frozen FAIL | no runtime authorization |
| NLI v1 | frozen FAIL | no runtime authorization |
| RRTIC-v1 | architecture only | no provider/filter/reranker |

`dedicated_reader_core=false`; un semantic/hybrid Reader runtime non è implementato né autorizzato.

## Boundary di compatibilità RC-1…RC-7 preservato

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
```

RC-5 conserva `POSSIBLE_CONTRADICTION`, `EXCEPTION`, `QUALIFICATION`, `TENSION` come PRE-ADMISSION relation candidates. RC-7 conserva exact two-sided provenance e caller rationale; automatic semantic matching resta assente.

## Post-RC-9 Evidence

RC-9 ha esposto un lexical retrieval gap misurato. Comparator v1 ha recuperato useful recall ma ha fallito hard-negative discrimination. NLI neutral-filter v1 ha migliorato discrimination ma ha fallito useful-recall safety. Il post-NLI reassessment ha classificato la capability mancante come **relation-contract mismatch**.

RRTIC-v1 congela typed relation suspicion e dieci qualifier dimensions. Non esegue model execution, filtering, reranking, evidence admission, contradiction adjudication o Canon mutation.

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
```

## Storage e Authority

| Superficie | Ruolo | Boundary |
|---|---|---|
| L0 | working cache | ephemeral |
| L1 | SQLite operational state | durable operational memory |
| L2 | pending/review | candidate staging |
| physical L3 | multi-status graph | not strict Canon |
| Guardian | structural integrity / structural policy boundary | not truth oracle |
| TruthGate | L3 admission authority | explicit admission path |
| TrustSnapshot | reconciliation | deny-dominant |
| CanonicalView | trusted read | strict trusted read-time projection |
| TRACE / provenance | audit / replay evidence | provenance != proof of truth |

SQLite resta ordinary active local-first. PostgreSQL/pgvector resta inattivo `active=false`; Import/Equivalence non è Activation, cutover/rollback né Admission Authority.

## Non-claims / Grant

Non vengono rivendicati dedicated/full autonomous Reader, semantic/hybrid Reader runtime, Reader FTS/ANN/vector DB, NLI/CrossEncoder runtime, RRTIC runtime provider, automatic identity/evidence/adjudication/Canon mutation, active PostgreSQL runtime, security/legal/GDPR certification o awarded grant.

NLnet resta **submitted / not selected / not awarded**; circa €50,000 è planning only.

Historical Italian source: `main@208f1c772ee3a112cb803d2413c120bef23adb05`. Current Italian refresh audit source: `main@e436577dc5ada4692e8fe399da861a44f800e2f1`.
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
