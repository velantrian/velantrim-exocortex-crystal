<!-- translation-source: docs/GLOSSARY.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/GLOSSARY.md@151b41c680190f7f3de729bf63e8e80a9d2285ce -->
<!-- current-translation-source: docs/GLOSSARY.md@7d03cce2c89f7a4c3fda85742eb358e6b49961f2 -->
<!-- d4-locale: fr -->
<!-- d4-boundary: physical-l3-not-strict-canon -->
<!-- d4-boundary: retrieval-score-not-evidence -->
<!-- d4-boundary: model-output-not-source-truth -->
<!-- d4-boundary: migration-proof-not-claim-proof -->
<!-- d4-nonclaim: import-is-not-activation -->
<!-- d4-nonclaim: reader-core-not-implemented -->
<!-- d4-nonclaim: nlnet-not-awarded -->
<!-- d4-nonclaim: security-legal-gdpr-not-certified -->
<!-- d4-nonclaim: native-speaker-editorial-not-certified -->
# 🇫🇷 Glossaire Crystal

## Authority / Storage

**physical L3** — surface physique de graphe/storage multi-status ; la présence physique n’implique pas l’appartenance au **strict Canon**.  
**strict Canon** — deny-dominant trusted read projection.  
**Guardian** — structural/safety admission boundary.  
**TruthGate** — policy admission boundary, pas un objective-truth oracle.  
**TrustSnapshot / CanonicalView** — trusted reconciliation/read surfaces.  
**`active=false`** — un backend/import target n’est pas l’ordinary active runtime.

## Reader Core

**Reader Core RC-1** — bounded evidence-linked source/session skeleton.  
**Reader Core RC-2** — source-version-bound caller-supplied Structural Document Map.  
**Reader Core RC-3** — explicit deterministic multi-pass ledger.  
**Reader Core RC-4** — source-linked PRE-ADMISSION proposition candidate registration.  
**Reader Core RC-5** — same-session/same-version explicit relation candidate registry.  
**Reader Core RC-6** — bounded working sets + caller-supplied `SUMMARY` avec provenance directe vers les RC-4 leaves.  
**Reader Core RC-7** — explicit cross-document candidate links entre différentes document identities.  
**Reader Core RC-8** — décision retrieval architecture/research terminée.  
**Reader Core RC-9** — deterministic offline BM25 PRE-ADMISSION candidate discovery implémentée.  
**Dedicated/full Reader Core** — Reader semantic autonome plus large ; non implémenté (`dedicated_reader_core=false`).

## RC-4 / RC-5 Vocabulary

**`EXTRACTED_PROPOSITION`** — RC-4 fidelity class ; pas un verified fact.  
**source owner** — attribution explicite Author/Speaker/Reported-source.  
**proposition presentation category** — catégorie de présentation de la source, pas une vérification Crystal.  
**`POSSIBLE_CONTRADICTION`** — suspicion RC-5 symétrique, pas une confirmed contradiction.  
**`EXCEPTION`** — directional RC-5 limiter.  
**`QUALIFICATION`** — directional RC-5 refinement.  
**`TENSION`** — symmetric tension candidate.  
**relation rationale** — raison explicite du caller et contexte d’audit, pas un truth proof.

```text
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
```

RC-7 kinds : `SUPPORTS`, `CONTRADICTS`, `ELABORATES`, `REFERENCES`, `DEFINES`, `EXAMPLE_OF`, `PREREQUISITE_FOR`, `SAME_TOPIC`, `POSSIBLE_SAME_CLAIM`.

**inspection basis** — descriptive caller metadata, pas un numeric similarity/confidence/identity score.  
**cross-document link provenance** — exact two-sided session/candidate/pass/node/source/locator provenance.

## Retrieval / Evaluation

**RC-9 lexical candidate discovery** — deterministic in-memory BM25 ranking sur un Reader proposition snapshot ; produit des inspection candidates, pas des Evidence Verdicts.  
**Evaluation Surface v2** — frozen judged adversarial retrieval surface.  
**Comparator v1** — pinned multilingual semantic comparator ; recall recovered, discrimination gate failed.  
**NLI neutral-filter v1** — preregistered bidirectional filter ; discrimination improved, useful-recall safety failed.

`LEXICAL_BASELINE_EXPOSES_MEASURED_GAP` — classification RC-9 conservée.  
`SEMANTIC_RECALL_RECOVERED_DISCRIMINATION_GATE_FAILED` — classification Comparator v1.  
`NLI_NEUTRAL_FILTER_GATE_FAILED` — classification NLI v1.

## RRTIC-v1

**Reader Retrieval Typed Inspection Contract v1** — architecture-only typed inspection contract gelé après relation-contract mismatch reassessment.

Relation families : `EQUIVALENCE_SUSPECT`, `RELATED_SUSPECT`, `CONTRADICTION_SUSPECT`, `QUALIFICATION_SUSPECT`, `TOPIC_ONLY_SUSPECT`, `UNKNOWN`.

Les qualifier dimensions couvrent entity/predicate binding, argument roles, polarity, modality/quantifier, temporal/version, jurisdiction, condition direction, units/thresholds et attribution/causality. State : `MATCH | MISMATCH | UNKNOWN | NOT_APPLICABLE`.

RRTIC-v1 n’est ni un modèle, ni reranker, ni truth engine, ni Accept/Reject policy, ni runtime provider.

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

Compatibilité RC-7 historique :

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

## Grant / Localization

**Funded delta** — nouveau travail mesurable au-delà de la verified pre-agreement baseline ; le travail déjà fusionné ne peut pas être budgeté de nouveau.  
**NLnet state** — **submitted / not selected / not awarded**. Environ **€50,000** est planning only ; **budget change: none** ; award reste **not awarded**.
**`CURRENT` translation** — current contre son source/parity marker explicite ; les anciens markers peuvent rester immutable provenance.  
**`REFRESH_NEEDED` translation** — traduction riche dont la governing English semantics a avancé.  
**Native-speaker editorial certification** — revue linguistique humaine indépendante ; son existence n’est pas impliquée par la présence d’une traduction.

Historical French glossary source : `151b41c680190f7f3de729bf63e8e80a9d2285ce`. Current French refresh audit source : `main@7d03cce2c89f7a4c3fda85742eb358e6b49961f2`.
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
