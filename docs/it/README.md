<!-- localization-index-source: main@51c205fe048fd69d39fcd47b43e042a50de432bc -->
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
<!-- current-italian-parity-source: main@e436577dc5ada4692e8fe399da861a44f800e2f1 -->
<!-- current-english-readme-source: main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883 -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

# 🇮🇹 Documentazione Crystal in italiano

Il pacchetto pubblico/localizzato italiano è aggiornato dalla sua presentazione Reader storica alla verità architetturale pubblica **post-RC-9 / post-NLI / RRTIC-v1**. L’inglese resta la primary source e il conflict resolver; la machine/evidence truth va risolta da GitHub live, `docs/ai/**`, implementation manifest, test eseguibili ed exact CI.

## 🧭 Routing

```text
👤 Human
README.it.md
   ↓
docs/it/README.md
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
nli_reader_runtime_filter = false
```

## 📚 Superfici italiane

| Gruppo | Documento | Stato |
|---|---|---|
| Root | [README.it.md](../../README.it.md) | current human-first presentation |
| D1 | [Quick Start](./QUICKSTART.md) | CURRENT; source semantics unchanged |
| D1 | [Status](./STATUS.md) | current post-RRTIC parity |
| D1 | [Implementation Status](./IMPLEMENTATION_STATUS.md) | current post-RRTIC parity |
| D2 | [Reviewer Guide](./REVIEWER_GUIDE.md) | CURRENT; unchanged D2 source |
| D2 | [Safety/Privacy/Failures](./SAFETY_PRIVACY_AND_FAILURES.md) | CURRENT; unchanged D2 source |
| D3 | [Architecture Overview](./ARCHITECTURE_OVERVIEW.md) | current post-RRTIC parity |
| D3 | [Storage/Authority](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) | current authority/storage parity |
| D4 | [Grant Overview](./GRANT_OVERVIEW.md) | current grant-safe parity |
| D4 | [Glossary](./GLOSSARY.md) | current Reader/RRTIC terminology |
| D5 | [Extended Reference Guide](./EXTENDED_REFERENCE_GUIDE.md) | current reviewer/reference parity |

## 🛡 Authority Firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

Restano preservati anche i boundary storici cross-document:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite resta ordinary active local-first. PostgreSQL/pgvector Reader resta inattivo: `active=false`. NLnet resta **submitted / not selected / not awarded**; circa €50,000 è planning only.

## 📎 Provenance di localizzazione

Il checkpoint root italiano storico `main@6b45bdd196eb42dea7bc30f58d69799b4b1712f2` resta provenance. Il phased source checkpoint `main@51c205fe048fd69d39fcd47b43e042a50de432bc` continua a far parte del contratto eseguibile D1/D3/D4/D5. Nessuno di questi anchor implica che il pacchetto italiano corrente sia ancora nello stato architetturale storico.

Italian parity refresh audit source: `main@e436577dc5ada4692e8fe399da861a44f800e2f1`. Human-first English README source: `main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883`.

Dopo questo milestone italiano, quattro Reader-dependent locale packs restano `REFRESH_NEEDED`; German, Spanish, French, Italian e Russian sono i current localized detail packs.

## 🌍 Navigazione localizzazione

- [Localization policy](../LOCALIZATION_POLICY.md)
- [Translation status](../TRANSLATION_STATUS.md)

Questi documenti definiscono la semantica dei source checkpoints e impediscono che un vecchio `CURRENT` venga interpretato automaticamente come parity con una fonte inglese successiva.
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
