<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: it -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

# Confini di sicurezza, privacy e fallimento

**Fonte:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

Questa panoramica non sostituisce test, security review o consulenza legale.

## Sicurezza epistemica

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian e TruthGate restano confini di ammissione. Le query pubbliche sono read-only;
l’ingest esplicito è il percorso di scrittura separato. Crystal non garantisce verità o zero
allucinazioni: il materiale non supportato deve essere bloccato, etichettato, rifiutato o
auditabile.

## Confine locale

L’installazione default non richiede cloud, LLM, telemetry o analytics. SQLite è il profilo
attivo ordinario. `auto` durable può scegliere LadybugDB opzionale o SQLite e blocca la
scelta; Mock resta stato dev/test esplicito. PostgreSQL/pgvector è solo target operatore
inattivo con `active=false`.

## Dati ed espansione opzionale

Possono essere memorizzati claims, metadata, provenance, stato epistemico, grafo,
restrictions, registri erasure/audit, Receipts, outbox, bundles, backups ed exports. I dati
escono dal confine locale solo con Anthropic, Neo4j remoto, Wikidata, Redis, migrazione
PostgreSQL, API ampia o copie esterne attivate esplicitamente.

## Encryption e secrets

`VELANTRIM_ENCRYPTION_KEY` protegge campi L1 selezionati, non automaticamente L3, backups,
exports, Receipts, logs o temporanei. Servono cifratura host e gestione chiavi. Credentials
non devono entrare in profiles, bundles, receipts, logs, issues o Notion.

## API, privacy ed erasure

Il baseline API usa authentication e loopback. L’esposizione esterna richiede TLS,
autenticazione revisionata, least privilege, limiti, monitoring e incident handling. Access,
rectification, restriction, erasure e processing record sono controlli tecnici, non
certificazione GDPR. Cancellare lo store attivo non cancella globalmente le copie.

## Reazioni sicure ai fallimenti

| Classe | Comportamento atteso |
|---|---|
| Claim non supportato | block, label o bounded refusal |
| Mutazione read-only | reject / nessun cambio |
| Conflitto profile | errore prima della cache backend |
| Dependency assente | errore esplicito, senza Mock nascosto |
| Import fallisce | rollback, `active=false` |
| Evidence mismatch | verification failure |
| Manomissione Receipt/audit | errore digest/hash |
| Migrazione troppo grande | fail closed ai limiti |
| Esposizione rete | solo esplicita e autenticata |
| Copia dopo erasure | inventario e cancellazione separati |

## Non-dichiarazioni

Crystal non è certificazione security/legal/GDPR, prova di scala arbitraria, runtime
PostgreSQL attivo, sistema di migrazione automatica, garanzia di verità perfetta,
AGI/coscienza o prova di grant NLnet assegnato.

Dettagli: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md) e [riepilogo inglese](../SAFETY_PRIVACY_AND_FAILURES.md).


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
