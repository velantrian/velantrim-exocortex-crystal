**Reconciliation-Status:** `IN_PROGRESS` — Reviewer-Check ausstehend; alte Status-/Source-Marker sind historische Provenienz.
<!-- translation-source: docs/REVIEWER_GUIDE.md@b7e6574dd7aefa2f32783ab79054fac6b3b4109f -->
<!-- translation-status: CURRENT -->
<!-- d2-locale: de -->
<!-- d2-boundary: public-ask-read-only -->
<!-- d2-boundary: postgresql-active=false -->
<!-- d2-boundary: erasure-not-global -->
<!-- d2-nonclaim: security-legal-gdpr-not-certified -->
<!-- d2-nonclaim: nlnet-not-awarded -->
# Leitfaden für Reviewer — Velantrim Exo-Cortex Crystal

**Englischer Quell-Checkpoint:** `main@b7e6574dd7aefa2f32783ab79054fac6b3b4109f`  
Dieser Leitfaden ist eine gepflegte Orientierung. Implementierungsnachweise bleiben der
Code in `main`, ausführbare Tests, exaktes CI, [TEST_REPORT.md](../../TEST_REPORT.md) und
das [Manifest](../status/implementation-manifest.json).

## 1. Gegenstand der Prüfung

Crystal ist öffentliche, lokale, quellengebundene und auditierbare Speicherinfrastruktur
für KI-Systeme. Die verifizierte Basis umfasst typisierte Claims, Guardian/TruthGate,
eine strikte Canon-Leseprojektion über multi-status L3, schreibgeschützte öffentliche
Abfragen, einen getrennten expliziten Ingest-Pfad, Receipts und Audit-Provenienz.

Nicht behauptet werden AGI, Bewusstsein, universelle Wahrheit, null Halluzinationen,
aktives PostgreSQL-Runtime, automatisches Backend-Switching, produktive Multi-Tenancy,
Sicherheits-/DSGVO-Zertifizierung oder ein bewilligter NLnet-Grant.

## 2. Reproduzieren

```bash
python -m pip install --upgrade pip
pip install -e '.[dev]'
pytest tests/ --cov=. --cov-fail-under=100
python scripts/eval_gate.py --out-dir eval-artifacts
bash scripts/ring_zero_mutation_gate.sh
bash scripts/check_docs_status.sh
```

Aktuelle Test- und Coverage-Zahlen stehen ausschließlich im englischen Testbericht.

## 3. Lese-/Schreibgrenze

```text
ask / receipt / MCP inspection → read-only
explicit ingest                → admission-capable write path
curator override               → explizit, attribuiert und auditiert
```

Das öffentliche `ask` nutzt `core.query_pipeline.query()` und darf Facts, ESM, L3,
Outbox, Episode-Links, Embedding-Identität oder unbekannte Kandidaten nicht verändern.
Ein begrenzter Refusal bei unzureichendem strikten Grounding ist erwartetes Verhalten.

`ingest` schreibt, aber Admission hängt weiterhin von Evidence, Claim-Typ, Policy und
TruthGate ab. Modellausgabe kann sich nicht selbst als verifizierte Welt-Tatsache bestätigen.

## 4. Storage und Migration

SQLite ist das gewöhnliche aktive Local-first-Profil. Ein erster dauerhafter `auto`-Start
kann optional LadybugDB wählen, falls installiert, sonst SQLite; Auswahl und nicht-geheimer
Locator werden gesperrt. Ein stiller Fallback auf ephemeres Mock ist verboten.

PostgreSQL/pgvector ist ein separater Operatorpfad: geprüftes Bundle → Version/TLS-Preflight
→ neues inaktives Schema → serialisierbarer Import → unabhängiger Read-only-Rehash → exakte
Äquivalenz; der Zielzustand bleibt `active=false`.

Import oder Äquivalenz ist keine Aktivierung, Auswahl, TruthGate-Zulassung, Canon-Mitgliedschaft,
Cutover, Rollback, Dual-Write oder Produktionsreife.

## 5. Security und Privacy

Defaultbetrieb benötigt weder Cloud, LLM, Telemetrie noch Analytics. Remote Neo4j,
Anthropic, Wikidata, Redis, PostgreSQL-Migration, breite API-Bindings und kopierte
Backups/Exports erweitern die Vertrauensgrenze nur durch Operatorentscheidung.

`VELANTRIM_ENCRYPTION_KEY` schützt ausgewählte L1-Felder, aber nicht automatisch jedes L3,
Backup, Bundle, Receipt, Log oder temporäre File. Secrets und credential-bearing DSNs dürfen
nicht in Profiles, Bundles, Receipts, Logs, Issues oder Notion gelangen.

Löschung im aktiven lokalen Store entfernt nicht automatisch Backups, Exporte,
Operator-Kopien, Remote-Systeme oder Drittanbieter-Daten.

## 6. Fail-closed-Prüfung

- Unsupported Claims werden blockiert, markiert oder begrenzt abgelehnt.
- Profile-/Locator-Konflikte scheitern vor Backend-Caching.
- Importfehler rollen zurück und lassen das Target `active=false`.
- Evidence-Mismatch und Receipt-/Audit-Manipulation werden erkannt.
- Oversized Input scheitert an festen Limits.
- Fehlende optionale Dependencies führen nicht zu einem versteckten dauerhaften Switch.
- Externe API-Exposition verlangt TLS, Authentifizierung, Least Privilege und Monitoring.

## 7. Checkliste

- [ ] Aktuelles `main` und exaktes CI identifiziert.
- [ ] Read-only Query von explizitem Ingest getrennt.
- [ ] Physisches L3 von strict Canon getrennt.
- [ ] Inaktiver PostgreSQL-Import von Activation getrennt.
- [ ] Netzwerkadapter, Secrets, Encryption- und Erasure-Grenzen geprüft.
- [ ] Keine Zertifizierung, Production Readiness oder Grant-Bewilligung abgeleitet.

Englische Details: [Reviewer Guide](../REVIEWER_GUIDE.md), [Security](../../SECURITY.md),
[Privacy](../../PRIVACY.md), [Failure Modes](../FAILURE_MODES.md) und
[Safety Summary](../SAFETY_PRIVACY_AND_FAILURES.md).

<!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

## Post-519-Status — IN_PROGRESS / Reviewer-Check ausstehend

Die deutsche Dokumentations-Reconciliation gegen `main@b663aa8eeb78569337b2353f0462fe230ea913cf` ist **IN_PROGRESS**; der Reviewer-Check steht aus. PR #519 ist in diesem Source-Stand gemergt und Issue #504 geschlossen. Die älteren `CURRENT`-/Hash-/Source-Marker bleiben unveränderte historische Checkpoint-Provenienz und sind keine Behauptung einer abgeschlossenen deutschen Prüfung.

Post-V1-Grenzen bleiben ausdrücklich erhalten: Reader Product Bridge v0.1 sowie lokale UTF-8-Text/Markdown- und PDF-Source-Bridges v0.1 (#455, #457, #458) sind bounded, read-side/pre-admission Komponenten und keine Produktions-, Modell-, Evidence-Admission- oder Canon-Write-Autorisierung. PR #464 / Issue #463 verlangt für public factual grounding replayable Evidence am exakt aufgelösten Claim; gleiche `fact_id`, historisches Verdict oder Receipt beweisen weder aktuelles Standing noch Truth.

Der aktuelle technische Vertrag ist begrenzt: SQLite-Schema v7 verwendet content-freie `fact_lineage(derived_fact_id, source_fact_id, created_at)` sowie `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)`. Lineage entsteht nur auf dem authentifizierten Curator-Supersede-Pfad nach ausdrücklicher Bestätigung genau einer Source; ein gewöhnliches Conflict-`SUPERSEDE` beweist keine Kausalität. Vollständige Abdeckung aller Producer-Pfade ist nicht bewiesen, Multi-Source-Lineage wird nicht unterstützt. Bounded Cascade-Fortsetzung/-Recovery nutzt dauerhaftes L1-Lineage plus erfasste legacy-L3-only-Target-IDs; Recovery ist keine neue Admission. Die physische L3-Projektion ist getrennt und keine Distributed Transaction.

Nicht behauptet werden globale Löschung von Backups/Exports/Remote-/Provider-Kopien/unabhängigen Stores, distributed atomicity/exactly-once, automatische Re-Formation/Re-Ingest, GDPR-/Rechtskonformität oder vollständige Producer-Abdeckung. PR #518 bleibt ein separater conflicting Draft mit `erasure_cascade_targets(parent_id, derived_id)` und darf ohne reviewed Migration/Unification nicht zusammengeführt werden. Die historische Diskrepanz `142 passed + 3 scenario failures` bleibt **UNRESOLVED** und ist kein neuer Testlauf; Exact-main-Run [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) ist ausschließlich vorhandene hosted Evidence (9/9 SUCCESS).

Die Unterscheidungen bleiben verbindlich: retrieval != evidence; evidence != truth; receipt != truth; physical L3 != strict Canon; implemented != activated; tested != authorized; lineage != admission; recovery != new admission. Native-speaker certification wurde nicht durchgeführt; Arabic RTL rendering wurde nicht durchgeführt.
