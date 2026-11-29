**Reconciliation-Status:** `IN_PROGRESS` — Reviewer-Check ausstehend; alte Status-/Source-Marker sind historische Provenienz.
<!-- translation-source: docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: de -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Sicherheits-, Datenschutz- und Fehlergrenzen

**Quelle:** `docs/SAFETY_PRIVACY_AND_FAILURES.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`

Diese Übersicht ersetzt weder Tests noch Security Review oder Rechtsberatung.

## Epistemische Sicherheit

```text
physical L3 != strict Canon
retrieval score != evidence
model output != verified fact
migration bundle != claim evidence
successful import != activation
```

Guardian und TruthGate bleiben Zulassungsgrenzen. Öffentliche Queries sind read-only,
explizites Ingest ist der getrennte Schreibpfad. Crystal garantiert weder Wahrheit noch
Null-Halluzinationen; nicht gestützte Inhalte sollen blockiert, markiert, abgelehnt oder
auditierbar werden.

## Lokale Vertrauensgrenze

Die Standardinstallation hat keine Pflichtabhängigkeit von Cloud, LLM, Telemetrie oder
Analytics. SQLite ist das gewöhnliche aktive Profil. Dauerhaftes `auto` kann optional
LadybugDB oder SQLite wählen und sperrt den Gewinner; Mock bleibt expliziter Dev/Test-Zustand.
PostgreSQL/pgvector ist nur ein inaktives Operator-Target mit `active=false`.

## Daten und optionale Erweiterung

Gespeichert werden können Claims, Metadaten, Provenienz, epistemischer Zustand, Graphen,
Restrictions, Erasure-/Audit-Daten, Receipts, Outbox, Migration Bundles, Backups und Exporte.
Daten verlassen die lokale Grenze nur durch explizite Aktivierung von Anthropic, Remote
Neo4j, Wikidata, Redis, PostgreSQL-Migration, breiter HTTP-API oder kopierten Dateien.

## Encryption und Secrets

`VELANTRIM_ENCRYPTION_KEY` schützt ausgewählte L1-Felder, nicht automatisch alle L3,
Backups, Exporte, Receipts, Logs oder temporären Files. Host-Verschlüsselung und Key
Management bleiben erforderlich. Credentials dürfen nie in Profiles, Bundles, Receipts,
Logs, Issues oder Notion gespeichert werden.

## API, Privacy und Erasure

Der dokumentierte API-Baseline nutzt Authentication und Loopback. Externe Exposition braucht
TLS, geprüfte Authentifizierung, Least Privilege, Limits, Monitoring und Incident Handling.
Access, Rectification, Restriction, Erasure und Processing Record sind Engineering Controls,
keine DSGVO-Zertifizierung. Aktive Löschung ist keine globale Löschung unabhängiger Kopien.

## Sichere Fehlerreaktionen

| Klasse | Erwartetes Verhalten |
|---|---|
| Unsupported Claim | Block, Label oder bounded refusal |
| Read-only Mutation | Reject / kein State Change |
| Profile Conflict | Fehler vor Backend Cache |
| Dependency fehlt | expliziter Fehler, kein verstecktes Mock |
| Import scheitert | Rollback, `active=false` |
| Evidence mismatch | Verification failure |
| Receipt/Audit tampering | Digest-/Hash-Fehler |
| Oversized migration | Fail closed an Limits |
| Network exposure | nur explizit und authentifiziert |
| Erasure copy survives | separates Inventory und Deletion |

## Non-Claims

Crystal ist keine Security-/Legal-/DSGVO-Zertifizierung, kein Arbitrary-Scale-Beweis,
kein aktives PostgreSQL-Runtime, keine Automatic-Migration-Garantie, keine perfekte Wahrheit,
kein AGI/Bewusstsein und kein Nachweis eines bewilligten NLnet-Grants.

Details: [Security](../../SECURITY.md), [Privacy](../../PRIVACY.md), [GDPR](../../GDPR.md),
[Failure Modes](../FAILURE_MODES.md) und [englische Übersicht](../SAFETY_PRIVACY_AND_FAILURES.md).

<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

## Post-519-Status — IN_PROGRESS / Reviewer-Check ausstehend

Die deutsche Dokumentations-Reconciliation gegen `main@b663aa8eeb78569337b2353f0462fe230ea913cf` ist **IN_PROGRESS**; der Reviewer-Check steht aus. PR #519 ist in diesem Source-Stand gemergt und Issue #504 geschlossen. Die älteren `CURRENT`-/Hash-/Source-Marker bleiben unveränderte historische Checkpoint-Provenienz und sind keine Behauptung einer abgeschlossenen deutschen Prüfung.

Post-V1-Grenzen bleiben ausdrücklich erhalten: Reader Product Bridge v0.1 sowie lokale UTF-8-Text/Markdown- und PDF-Source-Bridges v0.1 (#455, #457, #458) sind bounded, read-side/pre-admission Komponenten und keine Produktions-, Modell-, Evidence-Admission- oder Canon-Write-Autorisierung. PR #464 / Issue #463 verlangt für public factual grounding replayable Evidence am exakt aufgelösten Claim; gleiche `fact_id`, historisches Verdict oder Receipt beweisen weder aktuelles Standing noch Truth.

Der aktuelle technische Vertrag ist begrenzt: SQLite-Schema v7 verwendet content-freie `fact_lineage(derived_fact_id, source_fact_id, created_at)` sowie `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage entsteht nur auf dem authentifizierten Curator-Supersede-Pfad nach ausdrücklicher Bestätigung genau einer Source; ein gewöhnliches Conflict-`SUPERSEDE` beweist keine Kausalität. Vollständige Abdeckung aller Producer-Pfade ist nicht bewiesen, Multi-Source-Lineage wird nicht unterstützt. Bounded Cascade-Fortsetzung/-Recovery nutzt dauerhaftes L1-Lineage plus erfasste legacy-L3-only-Target-IDs; Recovery ist keine neue Admission. Die physische L3-Projektion ist getrennt und keine Distributed Transaction.

Nicht behauptet werden globale Löschung von Backups/Exports/Remote-/Provider-Kopien/unabhängigen Stores, distributed atomicity/exactly-once, automatische Re-Formation/Re-Ingest, GDPR-/Rechtskonformität oder vollständige Producer-Abdeckung. PR #518 bleibt ein separater conflicting Draft mit `erasure_cascade_targets(parent_id, derived_id)` und darf ohne reviewed Migration/Unification nicht zusammengeführt werden. Die historische Diskrepanz `142 passed + 3 scenario failures` bleibt **UNRESOLVED** und ist kein neuer Testlauf; Exact-main-Run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) ist ausschließlich vorhandene hosted Evidence (9/9 SUCCESS).

Die Unterscheidungen bleiben verbindlich: retrieval != evidence; evidence != truth; receipt != truth; physical L3 != strict Canon; implemented != activated; tested != authorized; lineage != admission; recovery != new admission. Native-speaker certification wurde nicht durchgeführt; Arabic RTL rendering wurde nicht durchgeführt.
