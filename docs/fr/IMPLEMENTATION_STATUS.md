<!-- translation-source: docs/IMPLEMENTATION_STATUS.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/IMPLEMENTATION_STATUS.md@a497b7d3cfbe59ca75b11d7449d5a728455b3130 -->
<!-- current-translation-source: docs/IMPLEMENTATION_STATUS.md@7d03cce2c89f7a4c3fda85742eb358e6b49961f2 -->
<!-- truthgate-v1-source: docs/IMPLEMENTATION_STATUS.md@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a -->
<!-- truthgate-v1-status: CURRENT -->
<!-- d1-locale: fr -->
<!-- d1-boundary: public-ask-read-only -->
<!-- d1-boundary: postgresql-active=false -->
<!-- d1-nonclaim: import-is-not-activation -->
<!-- d1-nonclaim: nlnet-not-awarded -->
# 🇫🇷 Crystal — état de l’implémentation

**Architecture checkpoint gelé :** `main@76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` / PR #392 ; post-merge CI `31771677028` — 9/9 SUCCESS.  
**Signed RC-9 implementation baseline :** `main@f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61` / PR #376 ; post-merge CI `31594027040`.  
**Dernière model-backed evaluation terminée :** NLI neutral-filter v1 / PR #389 — frozen gate FAIL.  
**Architecture contract courant gelé :** RRTIC-v1 / Issue #391 / PR #392 — aucune runtime authorization.  
**French parity audit base :** `main@7d03cce2c89f7a4c3fda85742eb358e6b49961f2`.

## TruthGate v1 — rapprochement d’implémentation après PR #440

Cette page D1 a été réévaluée par rapport au changement matériel de la politique anglaise dans `main@b4be6831a8b9f87cea815b6a0ef2c497a2d5059a`. L’admission `WORLD_FACT` par défaut utilise une politique fixe et versionnée : `DEFAULT_MIN_CONFIDENCE = 0.05`, `TRUTH_GATE_POLICY_VERSION = "truth-gate-v1-fixed-0.05"`. L’adaptation locale au processus reste de la télémétrie/recherche et ne modifie pas le seuil d’admission par défaut. Un `min_confidence` explicite reste un paramètre caller borné pour les flux internes/tests existants. Cela n’ajoute aucun runtime Reader/RAG/retrieval, n’active pas PostgreSQL/pgvector, n’étend pas Canon et ne transfère aucune autorité à Titan. Les anciens source markers sont conservés comme provenance historique.

## Reader capabilities réellement implémentées

```text
reader_core_rc1_skeleton               = true
reader_core_rc2_structural_map         = true
reader_core_rc3_multi_pass_mechanics   = true
reader_core_rc4_proposition_extraction = true
reader_core_rc5_relation_candidates    = true
reader_core_rc6_long_context_strategy  = true
reader_core_rc7_cross_document_links   = true
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core                  = false
semantic_hybrid_reader_runtime         = false
rrtic_runtime_authorization            = false
nli_reader_runtime_filter              = false
```

| Capability | État | Implémentation / signification |
|---|---|---|
| RC-1 source/session skeleton | **IMPLEMENTED** | `core/reader_core.py` |
| RC-2 structural map | **IMPLEMENTED** | `core/reader_structure.py` |
| RC-3 multi-pass mechanics | **IMPLEMENTED** | `core/reader_passes.py` |
| RC-4 proposition extraction | **IMPLEMENTED** | `core/reader_extraction.py` |
| RC-5 relation candidates | **IMPLEMENTED** | `core/reader_relations.py` |
| RC-6 bounded long-context strategy | **IMPLEMENTED** | `core/reader_long_context.py` |
| RC-7 explicit cross-document candidate links | **IMPLEMENTED** | `core/reader_cross_document.py` |
| RC-9 lexical candidate discovery | **IMPLEMENTED** | `core/reader_lexical_discovery.py` |
| Dedicated/full autonomous Reader | **NOT IMPLEMENTED** | `dedicated_reader_core=false` |
| Semantic/hybrid Reader runtime | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| Reader FTS / ANN / vector DB | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| NLI runtime filter / CrossEncoder reranker | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |
| RRTIC runtime provider | **NOT AUTHORIZED / NOT IMPLEMENTED** | — |

## Research / Evaluation Evidence — pas de runtime implementation

| Evidence / Contract | Résultat | Signification runtime |
|---|---|---|
| RC-8 retrieval decision | architecture/research complete | deterministic lexical baseline selected first |
| Evaluation Surface v2 | frozen judged surface | no runtime added |
| Comparator v1 | `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` | semantic comparator rejected as runtime authorization |
| NLI neutral-filter v1 | `NLI_NEUTRAL_FILTER_GATE_FAILED` | filter rejected as Reader retrieval stage |
| RRTIC-v1 | frozen typed inspection architecture contract | no model/filter/reranker/provider added |

## RC-9 retained evidence

- Recall@5 `0.937500`;
- Precision@5 `0.187500`;
- MRR `0.895833`;
- paired hard-negative rate@5 `1.000000`;
- useful hits `15/16`;
- hard-negative hits `4/4`;
- classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Ce sont des mesures de retrieval, pas une semantic/adjudication accuracy.

## Evaluation Surface v2

Frozen surface : 24 queries, 12 primary strata ×2, 6 candidates/query, 144/144 explicit qrels, judgment coverage `1.0`, K=5, SHA-256 `753cc550bc5fc47697aa6d7b1cda294bf11abaa08d515816e5e1db59eb526cdd`.

RC-9 v2 control : useful hits **42 / 48**, Recall@5 **0.875000**, fixed-slot Precision@5 **0.350000**, judged precision-over-returned **0.355932**, MRR **0.857639**, hard-negative hits **38 / 48**, hard-negative rate@5 **0.791667**.

## Comparator v1

Comparator v1 a atteint `48/48` useful v2 candidates avec Recall@5 `1.0` et MRR `1.0`, mais a remonté `41/48` hard negatives. Le historical RC-10 screen a remonté `4/4` hard negatives.

Classification : `SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED`. Aucun semantic/hybrid Reader runtime n’a été autorisé.

## NLI neutral-filter v1

Le filtre preregistered a réduit les v2 hard-negative hits à `18/48`, mais les useful hits à `46/48`; historical useful hits à `15/16`. No-recall-loss overlay et frozen gates FAIL.

Classification : `NLI_NEUTRAL_FILTER_GATE_FAILED`.

## RRTIC-v1 Contract

RRTIC-v1 répond au **relation-contract mismatch** post-NLI. Il gèle six suspicion-only relation families et dix structural qualifier dimensions afin qu’un futur discriminator soit évalué contre un contrat explicite de relations/qualifiers et non un simple scalar similarity score.

```text
EQUIVALENCE_SUSPECT
RELATED_SUSPECT
CONTRADICTION_SUSPECT
QUALIFICATION_SUSPECT
TOPIC_ONLY_SUSPECT
UNKNOWN

MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE
```

RRTIC-v1 n’est ni un filter, ni un reranker, ni du model execution, ni une identity engine, ni evidence admission, contradiction adjudication ou Canon mutation ; il n’enregistre pas automatiquement des RC-5 relations.

## Retained Authority Firewall

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
relation candidate != admitted evidence
contradiction candidate != confirmed contradiction
working-set coverage != comprehension proof
summary != evidence
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
retrieval match != evidence
similarity != identity
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
ranking != epistemic authority
candidate discovery != candidate adjudication
evaluation pass != runtime authorization
```

PostgreSQL/pgvector reste `active=false`. SQLite reste ordinary active local-first.

## Localization / Grant

La documentation française D1/D3/D4/D5 est actualisée dans Issue #414 contre `main@7d03cce2c89f7a4c3fda85742eb358e6b49961f2`. Les historical source markers restent de la provenance. Les six autres locale packs encore refresh-needed ne sont pas actualisés dans ce milestone.

NLnet reste **submitted / not selected / not awarded**. Environ €50,000 est planning only.

## Stop Boundary

La localization parity ne crée aucune nouvelle capability et n’autorise aucun nouveau model/discriminator/runtime milestone.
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
