<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: fr -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Frontières de sécurité, confidentialité et défaillance

**Source :** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

Cette vue ne remplace ni tests, ni revue de sécurité, ni conseil juridique.

## Sécurité épistémique

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian et TruthGate restent les frontières d’admission. Les requêtes publiques sont
read-only ; l’ingest explicite est l’écriture séparée. Crystal ne garantit ni vérité ni zéro
hallucination : le contenu non soutenu doit être bloqué, étiqueté, refusé ou auditable.

## Frontière locale

L’installation par défaut n’impose ni cloud, LLM, télémétrie ou analytics. SQLite est le
profil actif ordinaire. `auto` durable peut choisir LadybugDB optionnel ou SQLite et verrouille
le choix ; Mock reste un état dev/test explicite. PostgreSQL/pgvector est uniquement une
cible opérateur inactive avec `active=false`.

## Données et extension optionnelle

Peuvent être stockés claims, metadata, provenance, état épistémique, graphe, restrictions,
registrements d’erasure/audit, Receipts, outbox, bundles, backups et exports. Les données
sortent de la frontière locale seulement via Anthropic, Neo4j distant, Wikidata, Redis,
migration PostgreSQL, API élargie ou copies externes explicitement activées.

## Chiffrement et secrets

`VELANTRIM_ENCRYPTION_KEY` protège certains champs L1, pas automatiquement L3, backups,
exports, Receipts, logs ou temporaires. Le chiffrement hôte et la gestion de clés restent
nécessaires. Les credentials ne doivent jamais entrer dans profiles, bundles, receipts,
logs, issues ou Notion.

## API, confidentialité et effacement

Le baseline API utilise authentication et loopback. Une exposition externe exige TLS,
authentification revue, least privilege, limites, monitoring et incident handling. Access,
rectification, restriction, erasure et processing record sont des contrôles techniques,
pas une certification RGPD. Effacer le store actif n’efface pas globalement les copies.

## Réactions sûres aux défaillances

| Classe | Comportement attendu |
|---|---|
| Claim non soutenu | block, label ou bounded refusal |
| Mutation read-only | reject / aucun changement |
| Conflit profile | échec avant cache backend |
| Dépendance absente | erreur explicite, sans Mock caché |
| Import échoue | rollback, `active=false` |
| Evidence mismatch | verification failure |
| Manipulation Receipt/audit | échec digest/hash |
| Migration trop grande | fail closed aux limites |
| Exposition réseau | explicite et authentifiée |
| Copie après erasure | inventaire et suppression séparés |

## Non-revendications

Crystal n’est pas une certification sécurité/juridique/RGPD, une preuve d’échelle arbitraire,
un runtime PostgreSQL actif, un système de migration automatique, une garantie de vérité
parfaite, une AGI/conscience ou la preuve d’un grant NLnet attribué.

Détails : [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md) et [résumé anglais](../SAFETY_PRIVACY_AND_FAILURES.md).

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
