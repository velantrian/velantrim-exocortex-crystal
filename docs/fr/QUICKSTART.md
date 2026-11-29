<!-- translation-source: docs/QUICKSTART.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- translation-status: CURRENT -->
<!-- d1-locale: fr -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# 🚀 Démarrage rapide de Crystal

Ce guide lance la base locale sans dépendance obligatoire, ingère une affirmation
explicite, l’interroge via la frontière en lecture seule et vérifie un Receipt.

## Prérequis

- Python 3.11 ou 3.12 ;
- Git ;
- un emplacement local pour le dépôt et les données SQLite.

Le runtime par défaut n’impose ni LLM, ni fournisseur d’embeddings, ni service cloud.
Les extras de développement et de test installent les paquets optionnels de la suite complète.

## 1. Installation

```bash
git clone https://github.com/velantrian/velantrim-exocortex-crystal.git
cd velantrim-exocortex-crystal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
```

Sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

## 2. Vérifier le dépôt

```bash
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

Le checkpoint exact et les métriques attendues sont maintenus dans
[TEST_REPORT.md](../../TEST_REPORT.md), et non dupliqués ici comme exigences changeantes.

## 3. Choisir le stockage local persistant

```bash
export VELANTRIM_L3_BACKEND=sqlite
export VELANTRIM_L3_PATH=./data/canon.db
```

PowerShell :

```powershell
$env:VELANTRIM_L3_BACKEND = "sqlite"
$env:VELANTRIM_L3_PATH = ".\data\canon.db"
```

SQLite reste le profil local-first actif ordinaire. PostgreSQL/pgvector n’est qu’une voie
optionnelle d’import et d’équivalence inactive ; la cible reste `active=false`.

## 4. Ingérer explicitement une affirmation

```bash
velantrim ingest "Water boils at 100C at sea level"
```

`ingest` est une écriture. L’affirmation entre dans l’état opérationnel et passe par le
chemin d’admission Guardian/TruthGate configuré. Cela ne signifie pas que Crystal prouve
seul la vérité objective : l’admission dépend des preuves et de la politique.

## 5. Interroger via la frontière en lecture seule

```bash
velantrim ask "how does water behave"
```

Le `ask` public utilise `core.query_pipeline.query()` et ne doit ni créer ni modifier
des faits L0/L1, changer ESM, écrire L3, opérer l’outbox, enregistrer des liens d’épisode,
initialiser une empreinte d’embeddings absente ou persister des candidats inconnus.

En l’absence d’ancrage canonique strict, un refus borné est attendu. C’est un résultat
valide de la frontière de confiance, pas nécessairement une erreur d’exécution.

## 6. Créer et vérifier un Receipt

```bash
velantrim receipt "how does water behave" > receipt.json
velantrim verify-receipt receipt.json
```

Un Receipt scelle la requête, la réponse et les identifiants cités sous un digest, puis
peut rejouer les citations contre l’état courant. Il rend les altérations détectables ;
la signature HMAC optionnelle exige une clé locale de provenance.

## 7. Exécuter l’API optionnelle

```bash
pip install '.[api]'
velantrim-api
```

| Méthode | Route | Frontière |
|---|---|---|
| `GET` | `/health` | liveness/readiness |
| `POST` | `/ingest` | admission/écriture explicite |
| `POST` | `/ask` | requête strictement en lecture seule |
| `GET` | `/receipt?q=...` | requête plus Receipt |
| `POST` | `/verify-receipt` | rejeu du Receipt |
| `GET` | `/evidence/{fact_id}` | vue des preuves selon la politique |

L’API utilise une base bearer-token. Ce n’est pas un modèle complet d’autorisation
multi-tenant de production.

## 8. Exécuter la surface d’inspection MCP

```bash
python -m core.mcp_server
```

MCP fournit recherche en lecture seule, rapports mémoire, historique des faits,
recherche de conflits et vérification des Receipts. Aucun outil d’écriture canonique
n’est exposé.

## Erreurs fréquentes de frontière

```text
ask / receipt / MCP search → read-only
explicit ingest            → admission-capable write path
```

- Le L3 physique n’est pas le Canon strict.
- Confidence, duplication ou similarité de retrieval ne constituent pas, seules, une preuve.
- Un import ou une équivalence réussie n’est ni activation, ni cutover, ni sélection de backend.

## Documents suivants

- [README](../../README.md)
- [Carte de la documentation](../DOCUMENTATION_MAP.md)
- [Architecture](../ARCHITECTURE.md)
- [État de l’implémentation](../IMPLEMENTATION_STATUS.md)
- [Rapport de tests](../../TEST_REPORT.md)
- [Politique de sécurité](../../SECURITY.md)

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
