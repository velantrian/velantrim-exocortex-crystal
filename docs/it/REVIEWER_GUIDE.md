<!-- translation-source: docs/REVIEWER_GUIDE.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: it -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

# Guida per revisori — Velantrim Exo-Cortex Crystal

**Checkpoint inglese:** `main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`  
Questa guida è un orientamento mantenuto. Le prove di implementazione restano codice in
`main`, test eseguibili, CI esatto, [TEST_REPORT.md](../../TEST_REPORT.md) e
[manifest](../status/implementation-manifest.json).

## 1. Oggetto della revisione

Crystal è infrastruttura pubblica, local-first, source-grounded e verificabile per memoria
di sistemi IA. La base comprende claim tipizzati, Guardian/TruthGate, proiezione strict Canon
sopra L3 multi-status, query pubbliche read-only, percorso ingest esplicito separato,
Receipts e provenance auditabile.

Non dichiara AGI, coscienza, verità universale, zero allucinazioni, runtime PostgreSQL attivo,
switching automatico, multi-tenancy produttivo, certificazione security/GDPR o grant NLnet
assegnato.

## 2. Riprodurre la baseline

```bash
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

Le metriche mutevoli sono mantenute solo nel report di test inglese.

## 3. Confine lettura/scrittura

```text
ask / receipt / MCP inspection → read-only
explicit ingest                → admission-capable write path
curator override               → esplicito, attribuito e auditato
```

Il `ask` pubblico usa `core.query_pipeline.query()` e non deve mutare facts, ESM, L3,
outbox, episode links, identità embedding o candidati sconosciuti. Un rifiuto limitato con
grounding insufficiente è comportamento sicuro previsto.

`ingest` scrive, ma admission dipende da evidence, tipo di claim, policy e TruthGate.
L’output del modello non può autocertificarsi come fatto mondiale verificato.

## 4. Storage e migrazione

SQLite è il profilo attivo local-first ordinario. Il primo `auto` durable può scegliere
LadybugDB opzionale se installato, altrimenti SQLite; scelta e locator non segreto vengono
bloccati. Il fallback silenzioso a Mock effimero è vietato.

PostgreSQL/pgvector è un percorso operatore separato: bundle verificato → preflight
versione/TLS → nuovo schema inattivo → import serializzabile → re-hash indipendente read-only
→ equivalenza esatta; il target resta `active=false`.

Import/equivalence non è activation, selection, TruthGate admission, strict Canon,
cutover, rollback, dual-write o production readiness.

## 5. Sicurezza e privacy

Il default non richiede cloud, LLM, telemetry o analytics. Neo4j remoto, Anthropic,
Wikidata, Redis, migrazione PostgreSQL, API ampia o copie backup/export estendono il confine
solo per scelta operatore.

`VELANTRIM_ENCRYPTION_KEY` protegge campi L1 selezionati, non automaticamente ogni L3,
backup, bundle, Receipt, log o temporaneo. Credentials e DSN segreti non devono entrare in
profiles, bundles, receipts, logs, issues o Notion.

La cancellazione dal local store attivo non elimina automaticamente backups, exports,
copie operatore, sistemi remoti o dati terzi.

## 6. Fallimenti fail-closed

- Claim non supportati bloccati, etichettati o rifiutati in modo limitato.
- Conflitti profile/locator falliscono prima della cache backend.
- Fallimento import esegue rollback e mantiene `active=false`.
- Evidence mismatch e manomissione Receipt/audit vengono rilevati.
- Input troppo grande fallisce ai limiti.
- Dependency opzionale assente non causa switch durable nascosto.
- Esposizione esterna richiede TLS, authentication, least privilege e monitoring.

## 7. Checklist

- [ ] `main` e CI esatto identificati.
- [ ] Query read-only distinta da ingest esplicito.
- [ ] L3 fisico distinto da strict Canon.
- [ ] Import PostgreSQL inattivo distinto da activation.
- [ ] Rete, secrets, encryption ed erasure verificati.
- [ ] Nessuna certification, production readiness o grant award dedotta.

Fonti inglesi: [Reviewer Guide](../REVIEWER_GUIDE.md), [Security](../../SECURITY.md),
[Privacy](../../PRIVACY.md), [Failure Modes](../FAILURE_MODES.md) e
[Safety Summary](../SAFETY_PRIVACY_AND_FAILURES.md).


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
