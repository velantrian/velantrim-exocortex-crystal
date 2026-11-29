<!-- translation-source: docs/REVIEWER_GUIDE.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: fr -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Guide du relecteur — Velantrim Exo-Cortex Crystal

**Checkpoint anglais :** `main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`  
Ce guide est une orientation maintenue. Les preuves d’implémentation restent le code de
`main`, les tests exécutables, le CI exact, [TEST_REPORT.md](../../TEST_REPORT.md) et le
[manifest](../status/implementation-manifest.json).

## 1. Objet de la revue

Crystal est une infrastructure publique, local-first, liée aux sources et auditable pour la
mémoire des systèmes d’IA. La base vérifiée inclut claims typés, Guardian/TruthGate, une
projection stricte Canon au-dessus du L3 multi-états, des requêtes publiques read-only, un
chemin ingest explicite séparé, des Receipts et une provenance auditable.

Crystal ne revendique ni AGI, ni conscience, ni vérité universelle, ni zéro hallucination,
ni runtime PostgreSQL actif, ni switching automatique, ni multi-tenancy de production,
ni certification sécurité/RGPD, ni attribution du financement NLnet.

## 2. Reproduire la base

```bash
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

Les métriques variables se lisent uniquement dans le rapport de tests anglais.

## 3. Frontière lecture/écriture

```text
ask / receipt / MCP inspection → read-only
explicit ingest                → admission-capable write path
curator override               → explicite, attribué et audité
```

Le `ask` public utilise `core.query_pipeline.query()` et ne doit modifier ni facts, ESM,
L3, outbox, liens d’épisode, identité d’embedding ni candidats inconnus. Un refus borné
quand le grounding strict manque est un comportement sûr attendu.

`ingest` écrit, mais l’admission dépend toujours des evidence, du type de claim, de la policy
et de TruthGate. La sortie du modèle ne peut pas s’auto-certifier comme fait mondial vérifié.

## 4. Storage et migration

SQLite est le profil actif local-first ordinaire. Un premier `auto` durable peut choisir
LadybugDB optionnel s’il est installé, sinon SQLite ; le choix et le locator non secret sont
verrouillés. Le fallback silencieux vers Mock éphémère est interdit.

PostgreSQL/pgvector est une voie opérateur séparée : bundle vérifié → preflight version/TLS
→ nouveau schema inactif → import sérialisable → re-hash indépendant read-only → équivalence
exacte ; la cible reste `active=false`.

Import/equivalence n’est ni activation, ni sélection, ni admission TruthGate, ni strict
Canon, ni cutover, rollback, dual-write ou production readiness.

## 5. Sécurité et confidentialité

Le fonctionnement par défaut n’exige ni cloud, LLM, telemetry ou analytics. Neo4j distant,
Anthropic, Wikidata, Redis, migration PostgreSQL, API élargie et copies backup/export
étendent la frontière uniquement par décision opérateur.

`VELANTRIM_ENCRYPTION_KEY` protège certains champs L1, pas automatiquement tous les L3,
backups, bundles, Receipts, logs ou temporaires. Credentials et DSN secrets ne doivent pas
entrer dans profiles, bundles, receipts, logs, issues ou Notion.

L’effacement du store local actif ne supprime pas automatiquement backups, exports, copies
opérateur, systèmes distants ou données tierces.

## 6. Échecs fail-closed

- Claims non soutenus : blocage, étiquette ou refus borné.
- Conflit profile/locator : échec avant mise en cache du backend.
- Échec d’import : rollback et cible `active=false`.
- Evidence mismatch et manipulation Receipt/audit détectés.
- Entrée surdimensionnée rejetée par les limites.
- Dépendance optionnelle absente sans switch durable caché.
- Exposition externe exige TLS, authentication, least privilege et monitoring.

## 7. Checklist

- [ ] `main` et CI exact identifiés.
- [ ] Query read-only séparée de l’ingest explicite.
- [ ] L3 physique séparé du strict Canon.
- [ ] Import PostgreSQL inactif séparé de l’activation.
- [ ] Réseau, secrets, encryption et erasure vérifiés.
- [ ] Aucune certification, production readiness ou attribution de grant déduite.

Sources anglaises : [Reviewer Guide](../REVIEWER_GUIDE.md), [Security](../../SECURITY.md),
[Privacy](../../PRIVACY.md), [Failure Modes](../FAILURE_MODES.md) et
[Safety Summary](../SAFETY_PRIVACY_AND_FAILURES.md).

<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

## Rapprochement post-PR #519 — état courant

**Source de code de référence :** `main@b663aa8eeb78569337b2353f0462fe230ea913cf`. PR #519 est fusionnée et l’Issue #504 est fermée. Cette mise à jour est une synchronisation documentaire française dans une Draft PR séparée, `IN_PROGRESS`, et ne doit pas être présentée comme fusionnée. Aucun changement de runtime, de schéma ou d’autorité n’est proposé par ce travail documentaire.

### Cycle V1 et surfaces post-V1

Le cycle V1 est **COMPLETE / 100% / FREEZE-STABILITY** ; V1 P0/P1 = `0 / 0`, la gouvernance post-V1 #432 est `CLOSED / COMPLETED`, et l’étape automatique suivante est `NONE`. Les Reader Product Bridge v0.1, local UTF-8 text/Markdown source bridge v0.1 et local PDF source bridge v0.1 sont des composants bornés post-V1, en lecture et PRE-ADMISSION : ils ne donnent aucune autorisation de modèle/semantic runtime, d’admission Evidence, d’écriture Canon ou d’usage production. Les anciennes métriques, checkpoints et compteurs restent des preuves historiques et ne constituent pas le jalon courant.

### Evidence-standing public et TrustSnapshot

Pour le grounding factuel public, un fait `VERIFIED` doit conserver une evidence rejouable qualifiante liée à l’exact claim résolu par le `TrustSnapshot` courant (#464). Un `fact_id` correspondant, un verdict historique ou un Receipt scellé ne suffit pas ; la perte du support courant ne prouve pas la fausseté. Cette condition relève de l’autorité de lecture, et ne constitue ni une nouvelle admission, ni une réécriture de l’ESM ou des décisions historiques.

### Lineage confirmée et récupération bornée

Dans SQLite schema v7, `fact_lineage(derived_fact_id, source_fact_id, created_at)` est une relation durable sans contenu, et `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` conserve des identifiants sans contenu, y compris des cibles L3-only legacy capturées avant la projection. La lineage n’est enregistrée que sur le chemin supporté `authenticated curator supersede`, après confirmation explicite d’exactement une source. Un conflit ordinaire `SUPERSEDE` ne prouve pas la causalité ; un fait auparavant indépendant ne reçoit pas de lineage rétroactivement. La complétude sur tous les producer paths et la lineage multi-source ne sont pas démontrées.

La continuation/récupération bornée consomme les identifiants L1 durables et les snapshots de cibles ; la récupération n’est pas une nouvelle admission. La projection physique L3 reste une opération séparée, rejouable, et non une transaction distribuée. Ne pas en déduire l’atomicité distribuée/exactly-once, la suppression globale des backups, exports, copies remote/provider ou stores indépendants, la conformité juridique/GDPR, ni la re-formation ou le re-ingest automatique de connaissances effacées.

La Draft PR #518 reste un candidat distinct avec le schéma incompatible `erasure_cascade_targets(parent_id, derived_id)` ; elle ne doit pas être combinée ni considérée comme fermée sans migration/unification de schéma revue. La divergence historique indépendante `142 passed + 3 scenario failures` reste `UNRESOLVED` : noms et logs inconnus, elle n’a pas été relancée et n’est ni un nouveau run ni réfutée. Le run CI hébergé exact-main `46235582855` est une preuve fournie pour `main` avec 9/9 checks `SUCCESS`, pas une exécution locale de cette synchronisation.

### Invariants et revue

Les invariants restent normatifs : `retrieval != evidence`, `evidence != truth`, `physical L3 != strict Canon`, `implemented != activated`, `tested != authorized`, `lineage != admission`, `recovery != new admission`. Les anciens markers `CURRENT`, SHA, dates et métriques ci-dessus restent visibles comme provenance historique et ne doivent pas être lus comme l’état post-#519 actuel. Revue humaine/native-speaker non effectuée ; aucun rendu Arabic RTL n’a été vérifié. Cette note ne constitue ni publication, ni certification linguistique, ni déclaration de merge de ce travail documentaire.
