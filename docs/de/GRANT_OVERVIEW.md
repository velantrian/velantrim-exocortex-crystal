**Reconciliation-Status:** `IN_PROGRESS` — Reviewer-Check ausstehend; alte Status-/Source-Marker sind historische Provenienz.
<!-- translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@51c205fe048fd69d39fcd47b43e042a50de432bc -->
<!-- translation-status: CURRENT -->
<!-- historical-translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@151b41c680190f7f3de729bf63e8e80a9d2285ce -->
<!-- current-translation-source: docs/PROJECT_GRANT_AND_GOVERNANCE.md@ad8cec8c868f64b6dfbdc3bf3087230f59c3861c -->
<!-- d4-locale: de -->
<!-- d4-boundary: physical-l3-not-strict-canon -->
<!-- d4-boundary: retrieval-score-not-evidence -->
<!-- d4-boundary: model-output-not-source-truth -->
<!-- d4-boundary: migration-proof-not-claim-proof -->
<!-- d4-nonclaim: import-is-not-activation -->
<!-- d4-nonclaim: reader-core-not-implemented -->
<!-- d4-nonclaim: nlnet-not-awarded -->
<!-- d4-nonclaim: security-legal-gdpr-not-certified -->
<!-- d4-nonclaim: native-speaker-editorial-not-certified -->
# 🇩🇪 Crystal — Förder- und Governance-Überblick

## 🎓 Funding truth

```text
programme: NLnet NGI0 Commons Fund
proposal: submitted
review: completed
award: not awarded
budget change: none
```

NLnet bleibt **submitted / not selected / not awarded**. Ungefähr **€50,000** sind ausschließlich planning/transparency context, kein approved budget, grant award oder payment commitment.

## 🧬 Existing baseline

```text
RC-1 = bounded source/session skeleton
RC-2 = bounded structural map
RC-3 = bounded pass mechanics
RC-4 = bounded proposition candidates
RC-5 = bounded relation candidates
RC-6 = bounded long-context working sets
RC-7 = explicit cross-document candidates
RC-8 = completed architecture/research decision
RC-9 = implemented lexical PRE-ADMISSION discovery
```

Comparator v1, NLI neutral-filter v1 und RRTIC-v1 gehören ebenfalls zur existing pre-agreement research/architecture history. Sie dürfen später nicht als neu finanzierte Runtime-Lieferung umetikettiert werden.

```text
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core = false
semantic_hybrid_reader_runtime = false
rrtic_runtime_authorization = false
```

Der Ausdruck „dedicated Reader not implemented“ bezieht sich auf den **vollständigen/autonomen Reader**, nicht auf die bounded RC-1…RC-7- und RC-9-Layer, die implementiert sind.

## Evidence / Authority Boundary

Erhaltener RC-9 historical control: Recall@5 `0.937500`, Precision@5 `0.187500`, MRR `0.895833`, useful hits `15/16`, hard-negative hits `4/4`; classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

Comparator v1 stellte useful recall wieder her, scheiterte aber an hard-negative discrimination. NLI neutral-filter v1 verbesserte discrimination, scheiterte aber an useful-recall safety. RRTIC-v1 friert nach dem relation-contract mismatch reassessment einen typed-inspection Vertrag ein.

```text
physical L3 != strict Canon
EXTRACTED_PROPOSITION != verified fact
Reader candidate != admitted evidence
contradiction candidate != confirmed contradiction
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
qualifier mismatch != truth decision
evaluation pass != runtime authorization
```

Historische Cross-document-Kompatibilität bleibt:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite bleibt ordinary active local-first. PostgreSQL/pgvector bleibt inaktiv `active=false`; Import/Equivalence bedeutet weder Activation noch funded runtime delivery.

## Future funded delta

Nur Arbeit, die zum Zeitpunkt einer Vereinbarung tatsächlich fehlt und separat messbar ist, kann future funded delta werden. Mögliche Kategorien können reproduzierbare Release-/Audit-Evidence, Source-Span-/Replay-Verbesserungen, größere Evaluation-Fixtures, Operational-Storage-Lifecycle-Proof, reviewer-facing Evidence Tooling, Accessibility/Localization oder separat autorisierte Retrieval-Experimente unter preregistered gates umfassen.

Bereits gemergte RC-1…RC-9 / Comparator / NLI / RRTIC-Historie darf nicht doppelt budgetiert werden.

## Governance

Bedeutende Architektur-/Invariant-Änderungen beginnen mit Issue/RFC und benötigen executable evidence, current docs und exact CI. Präsentation darf Klarheit verbessern, aber keine Capability, Authority oder Funding State erzeugen.

## Localization provenance

Historischer deutscher Grant-Source: `151b41c680190f7f3de729bf63e8e80a9d2285ce`. Current German refresh audit source: `main@ad8cec8c868f64b6dfbdc3bf3087230f59c3861c`. Historischer post-German-Milestone-Stand: sieben Sprachen waren damals `refresh-needed`; diese Zahl ist nicht der aktuelle post-519-Status. Der vorliegende deutsche Overlay bleibt eine ungemergte `IN_PROGRESS`-Dokumentationssynchronisierung.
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

## Post-519-Status — IN_PROGRESS / Reviewer-Check ausstehend

Post-V1-Arbeit bleibt bounded und getrennt von Funding- oder Runtime-Claims: Reader Product Bridge v0.1 sowie lokale UTF-8-Text/Markdown- und PDF-Source-Bridges v0.1 (#455, #457, #458) sind read-side/pre-admission. PR #519 liefert nur den begrenzten, content-freien one-source-Lineage-/Cascade-Vertrag; Recovery ist keine neue Admission. Retrieval != evidence; evidence != truth; receipt != truth.

Diese deutsche Oberfläche wird gegen `main@b663aa8eeb78569337b2353f0462fe230ea913cf` reconciliert; PR #519 ist gemergt, Issue #504 geschlossen, und der deutsche Reviewer-Check steht noch aus. Alte `CURRENT`-/Hash-/Source-Marker bleiben historische Provenienz. Details zu SQLite-Schema v7, begrenztem one-source-Lineage, Cascade-Recovery und den Nicht-Claims stehen in [Status](./STATUS.md) bzw. [Implementierungsstatus](./IMPLEMENTATION_STATUS.md). Native-speaker review und Arabic-RTL-Rendering wurden nicht durchgeführt.

PR #518 bleibt ein separater inkompatibler Draft mit `erasure_cascade_targets(parent_id, derived_id)` und darf nicht ohne reviewed Schema-Migration/Unification zusammengeführt werden. Die historische unabhängige Akzeptanzabweichung `142 passed + 3 scenario failures` bleibt **UNRESOLVED**; Namen/Logs sind unbekannt und sie wurde in dieser Dokumentationsarbeit nicht erneut ausgeführt. Hosted-main-CI `46235582855` (9/9 SUCCESS) ist vorhandene Evidence für `main@b663aa8eeb78569337b2353f0462fe230ea913cf`, kein lokaler Lauf.

```text
retrieval != evidence
evidence != truth
receipt != truth
lineage != admission
recovery != new admission
```
