**Reconciliation-Status:** `IN_PROGRESS` — Reviewer-Check ausstehend; alte Status-/Source-Marker sind historische Provenienz.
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
<!-- current-german-parity-source: main@ad8cec8c868f64b6dfbdc3bf3087230f59c3861c -->
<!-- current-english-readme-source: main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883 -->
# 🇩🇪 Crystal-Dokumentation auf Deutsch

Das deutsche public/localized Paket ist von seiner historischen RC-1/RC-2-Darstellung auf die aktuelle **post-RC-9 / post-NLI / RRTIC-v1** Public-Architecture-Truth aktualisiert. English bleibt primary source und conflict resolver; machine/evidence truth wird aus live GitHub, `docs/ai/**`, dem implementation manifest, ausführbaren Tests und exact CI aufgelöst.

## 🧭 Routing

```text
👤 Human
README.de.md
   ↓
docs/de/README.md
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
```

## 📚 Deutsche Surfaces

| Gruppe | Dokument | Status |
|---|---|---|
| Root | [README.de.md](../../README.de.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Quick Start](./QUICKSTART.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Status](./STATUS.md) | IN_PROGRESS; reviewer check pending |
| D1 | [Implementation Status](./IMPLEMENTATION_STATUS.md) | IN_PROGRESS; reviewer check pending |
| D2 | [Reviewer Guide](./REVIEWER_GUIDE.md) | IN_PROGRESS; reviewer check pending |
| D2 | [Safety/Privacy/Failures](./SAFETY_PRIVACY_AND_FAILURES.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Architecture Overview](./ARCHITECTURE_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D3 | [Storage/Authority](./STORAGE_AND_AUTHORITY_BOUNDARIES.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Grant Overview](./GRANT_OVERVIEW.md) | IN_PROGRESS; reviewer check pending |
| D4 | [Glossary](./GLOSSARY.md) | IN_PROGRESS; reviewer check pending |
| D5 | [Extended Reference Guide](./EXTENDED_REFERENCE_GUIDE.md) | IN_PROGRESS; reviewer check pending |

## 🛡 Authority Firewall

```text
retrieval match != evidence
similarity != identity
ranking != epistemic authority
candidate discovery != candidate adjudication
NLI label != proposition identity
RRTIC suspicion != adjudicated relation
evaluation pass != runtime authorization
physical L3 != strict Canon
```

Historische Cross-document-Grenzen bleiben erhalten:

```text
cross-document link != Canon relation
same-topic != same proposition
possible-same-claim != claim identity
similarity signal != identity proof
repetition across sources != corroboration
```

SQLite bleibt ordinary active local-first. PostgreSQL/pgvector Reader bleibt inaktiv: `active=false`. NLnet bleibt **submitted / not selected / not awarded**; ungefähr €50,000 sind planning only.

## 📎 Localization provenance

Der historische deutsche Root-Checkpoint `main@6b45bdd196eb42dea7bc30f58d69799b4b1712f2` bleibt Provenienz. Der phased source checkpoint `main@51c205fe048fd69d39fcd47b43e042a50de432bc` bleibt Teil des ausführbaren D1/D3/D4/D5-Vertrags. Beide bedeuten nicht, dass das aktuelle deutsche Paket auf diesem alten Architekturstand stehen bleibt.

German parity refresh audit source: `main@ad8cec8c868f64b6dfbdc3bf3087230f59c3861c`. Human-first English README source: `main@3bc9f4c3b7ad30a3d0cc7a59904f26509a5a1883`.

Historischer post-German-Milestone-Stand: sieben andere Reader-dependent locale packs waren damals `REFRESH_NEEDED`; das ist kein aktueller Zähler. Nachfolgende Parity-Meilensteine führten zum historischen D5-Inventar `0 REFRESH_NEEDED`; dieser neue deutsche Overlay bleibt gegen den angegebenen main-Stand `IN_PROGRESS`.

## 🌍 Localization navigation

- [Localization policy](../LOCALIZATION_POLICY.md)
- [Translation status](../TRANSLATION_STATUS.md)

Diese Dokumente definieren Source-Checkpoint-Semantik und verhindern, dass ein historisches `CURRENT` automatisch als Parität mit einem späteren English source missverstanden wird.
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

Die deutsche Dokumentations-Reconciliation gegen `main@b663aa8eeb78569337b2353f0462fe230ea913cf` ist **IN_PROGRESS**; der Reviewer-Check steht aus. PR #519 ist in diesem Source-Stand gemergt und Issue #504 geschlossen. Die älteren `CURRENT`-/Hash-/Source-Marker bleiben unveränderte historische Checkpoint-Provenienz und sind keine Behauptung einer abgeschlossenen deutschen Prüfung.

Post-V1-Grenzen bleiben ausdrücklich erhalten: Reader Product Bridge v0.1 sowie lokale UTF-8-Text/Markdown- und PDF-Source-Bridges v0.1 (#455, #457, #458) sind bounded, read-side/pre-admission Komponenten und keine Produktions-, Modell-, Evidence-Admission- oder Canon-Write-Autorisierung. PR #464 / Issue #463 verlangt für public factual grounding replayable Evidence am exakt aufgelösten Claim; gleiche `fact_id`, historisches Verdict oder Receipt beweisen weder aktuelles Standing noch Truth.

Der aktuelle technische Vertrag ist begrenzt: SQLite-Schema v7 verwendet content-freie `fact_lineage(derived_fact_id, source_fact_id, created_at)` sowie `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage entsteht nur auf dem authentifizierten Curator-Supersede-Pfad nach ausdrücklicher Bestätigung genau einer Source; ein gewöhnliches Conflict-`SUPERSEDE` beweist keine Kausalität. Vollständige Abdeckung aller Producer-Pfade ist nicht bewiesen, Multi-Source-Lineage wird nicht unterstützt. Bounded Cascade-Fortsetzung/-Recovery nutzt dauerhaftes L1-Lineage plus erfasste legacy-L3-only-Target-IDs; Recovery ist keine neue Admission. Die physische L3-Projektion ist getrennt und keine Distributed Transaction.

Nicht behauptet werden globale Löschung von Backups/Exports/Remote-/Provider-Kopien/unabhängigen Stores, distributed atomicity/exactly-once, automatische Re-Formation/Re-Ingest, GDPR-/Rechtskonformität oder vollständige Producer-Abdeckung. PR #518 bleibt ein separater conflicting Draft mit `erasure_cascade_targets(parent_id, derived_id)` und darf ohne reviewed Migration/Unification nicht zusammengeführt werden. Die historische Diskrepanz `142 passed + 3 scenario failures` bleibt **UNRESOLVED** und ist kein neuer Testlauf; Exact-main-Run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) ist ausschließlich vorhandene hosted Evidence (9/9 SUCCESS).

Die Unterscheidungen bleiben verbindlich: retrieval != evidence; evidence != truth; receipt != truth; physical L3 != strict Canon; implemented != activated; tested != authorized; lineage != admission; recovery != new admission. Native-speaker certification wurde nicht durchgeführt; Arabic RTL rendering wurde nicht durchgeführt.
