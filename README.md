# 🔱 Velantrim ExoCortex — Crystal

> 🌐 🇬🇧 **English** · 🇩🇪 [Deutsch](./README.de.md) · 🇫🇷 [Français](./README.fr.md) · 🇪🇸 [Español](./README.es.md) · 🇮🇹 [Italiano](./README.it.md) · 🇷🇺 [Русский](./README.ru.md) · 🇨🇳 [简体中文](./README.zh-CN.md) · 🇸🇦 [العربية](./README.ar.md) · 🇯🇵 [日本語](./README.ja.md) · 🇮🇳 [हिन्दी](./README.hi.md)

## 💠 Memory and evidence infrastructure that keeps retrieval separate from truth

Crystal grew out of a broader aim: to help people develop their ideas with an AI partner that can build on past work. Its focus is the memory foundation: making the sources of claims and the decisions about what to trust open to inspection.

Crystal is a **local-first research and implementation line for auditable AI memory**. It separates discovery, provenance, evidence admission, epistemic authority, trusted canonical state and presentation so that finding relevant material does not automatically make that material true.

> 👤 **New to Crystal?** Read this page first. It is the human landing page.
>
> 🤖 **AI / agents / automated auditors:** start with **[Special for AI →](./docs/ai/README.md)**. Do not reconstruct current repository state from this narrative README.
>
> 📚 **Want the deeper architecture?** Continue to **[Deep System Overview →](./docs/OVERVIEW.md)**.

`v0.3.0` · 🎯 **100% line-coverage gate** · 🧬 **Ring Zero mutation gate** · ✅ **9 permanent CI jobs** · 🐍 **standard-library-first default runtime** · ⚖️ **AGPL-3.0**

## 👋 What Crystal is — and why it exists

Retrieval systems are good at answering:

> “What looks relevant?”

Crystal is built around the harder follow-up questions:

- Where did this information come from?
- Does it support the same proposition, or only a related one?
- Is it admissible evidence?
- Has a contradiction actually been adjudicated?
- What is allowed to enter trusted memory?
- What may the system safely present as grounded?

The central rule is deliberately conservative:

> **Discovery may propose what deserves inspection. Authority is a separate decision path.**

For example, an assistant may find an old note saying that a decision was approved. Finding the note is useful; treating it as current approval also requires checking its source, context and recorded decisions.

## 🧠 Mental model

```mermaid
mindmap
  root((💠 Crystal))
    🔎 Discovery
      sources
      Reader
      candidate retrieval
    🧾 Evidence
      provenance
      support
      admission
    🛡 Authority
      Guardian
      TruthGate
    🏛 Canon
      authorized local state
    💬 Presentation
      grounded answer
      bounded refusal
    🔬 Research
      evaluation
      falsification
      architecture
```

This map answers **what conceptual domains exist**. The important distinction is not “retrieval versus no retrieval.” It is **candidate discovery versus epistemic authorization**.

## 🗺️ Architecture in one view

### ⚙️ Authority flow

```text
                 DISCOVERY SIDE                         AUTHORITY SIDE

📥 source → 📖 Reader → 🔎 candidates       │       🧾 evidence boundary
                                            │                ↓
              may surface                   │       🛡 Guardian → TruthGate
              may compare                   │                ↓
              may inspect                   │            🏛 Canon
                                            │                ↓
                                            │       💬 answer / refusal

                 proposal                    │          authorization
```

A retrieval score, model label or typed suspicion cannot mutate trusted state; physical L3 is not strict Canon, and `TrustSnapshot` / `CanonicalView` reconcile current records rather than allowing discovery, a stored node or a historic verdict to bypass read authority.

## 🌳 Project tree

```text
💠 Crystal
│
├── 📖 Reader
│   ├── RC-1…RC-7 bounded implemented layers
│   ├── RC-9 deterministic lexical PRE-ADMISSION candidate discovery
│   └── RRTIC-v1 typed inspection contract — architecture only
│
├── 🧾 Evidence & provenance
│
├── 🛡 Guardian / TruthGate
│
├── 🏛 Memory / Canon
│   ├── SQLite — ordinary active local-first path
│   └── PostgreSQL/pgvector — inactive equivalence/import target
│
├── 💬 Read-only query / presentation
│
├── 🧪 Evaluation
│   ├── RC-9 lexical baseline
│   ├── Comparator v1 — frozen gate FAIL
│   └── NLI neutral-filter v1 — frozen gate FAIL
│
├── 🤖 AI documentation interface
├── ⚙ Machine-readable implementation truth
└── 🔬 Evidence / history surfaces
```

This tree answers **how the system is decomposed**, rather than repeating the conceptual relationships above.

## 🔄 Architecture topology

```mermaid
flowchart LR
    S["📥 Sources"] --> R["📖 Reader"]
    R --> D["🔎 Candidate discovery"]
    R --> P["🧾 Provenance"]
    D --> I["🧬 Typed inspection"]
    P --> E["🧾 Evidence boundary"]
    I --> E
    E --> G["🛡 Guardian / TruthGate"]
    G --> C["🏛 Canon"]
    C --> Q["💬 Grounded presentation"]
    X["🔬 Tests · evaluation · evidence"] -. constrain .-> D
    X -. constrain .-> G
```

The topology is intentionally asymmetric: discovery can generate candidates, but trusted-state transitions remain behind explicit authority boundaries.

## 📊 What exists today

| Area | State | Meaning |
|---|---|---|
| 📖 Reader RC-1…RC-7 | ✅ **Implemented** | bounded source, structure, pass, proposition, relation, long-context and explicit cross-document layers |
| 🔎 Reader RC-9 | ✅ **Implemented** | deterministic offline BM25 PRE-ADMISSION candidate discovery |
| 🧪 Comparator v1 | 🧊 **Frozen evaluation** | semantic recall recovered; discrimination gate failed |
| 🧪 NLI neutral-filter v1 | 🧊 **Frozen evaluation** | discrimination improved; recall-safety gate failed |
| 🧬 RRTIC-v1 | 📐 **Frozen architecture contract** | typed relation suspicion + structural qualifier inspection; no runtime provider |
| 🏛 SQLite | ✅ **Active local-first** | ordinary active storage/runtime path |
| 🗄 PostgreSQL/pgvector | ⛔ **Inactive** | import/equivalence target only; `active=false`; no Reader activation |
| 🧠 Semantic/hybrid Reader runtime | ❌ **Not authorized** | no Reader FTS/ANN/vector backend or NLI/RRTIC runtime stage |
| 🤖 Dedicated/full autonomous Reader | ❌ **Not implemented** | bounded Reader layers exist; no full autonomous Reader core |

### 🧩 Post-V1 implemented boundaries
Reader Product Bridge v0.1 and local UTF-8 text/Markdown/PDF source bridges (#455/#457/#458) are bounded post-V1 read paths for caller-supplied inspection before admission, not semantic/model, admission, Canon-write or production authority. A public factual `VERIFIED` answer requires qualifying replayable evidence bound to the exact `TrustSnapshot`-resolved claim (#464); a fact ID, historical verdict or sealed receipt alone is insufficient, loss of support does not prove falsity, and this read-authority rule neither admits new evidence nor rewrites past decisions. For lifecycle risks, implementation flags and verification, see [Current Status](./docs/STATUS.md), [Safety, Privacy and Failure Boundaries](./docs/SAFETY_PRIVACY_AND_FAILURES.md), [Implementation Status](./docs/IMPLEMENTATION_STATUS.md), [TEST_REPORT](./TEST_REPORT.md) and the [implementation manifest](./docs/status/implementation-manifest.json).

### 🧭 RC-6 compatibility note

**RC-6** builds bounded working sets while preserving **direct RC-4 leaf provenance**. Any summary is only a **caller-supplied `SUMMARY`**; working-set coverage is not comprehension proof, and **RC-7** remains the explicit cross-document candidate layer above that boundary.

### 🧬 Confirmed lineage and bounded erasure (PR #519)
On [main@b663aa8eeb78569337b2353f0462fe230ea913cf](https://github.com/velantrian/velantrim-exocortex-crystal/commit/b663aa8eeb78569337b2353f0462fe230ea913cf), [PR #519](https://github.com/velantrian/velantrim-exocortex-crystal/pull/519) is merged and Issue #504 is closed. SQLite schema v7 records content-free one-source lineage only after authenticated curator confirmation on the supported supersede path, plus durable `erasure_cascade_targets(source_fact_id, dependent_fact_id, captured_at)` IDs; ordinary conflict `SUPERSEDE` is not causal proof. Recovery is limited to recorded targets (including captured legacy L3-only targets) and is not a new admission; producer-path coverage and multi-source lineage remain unproven. This does not establish global deletion of backups/exports/remote copies, distributed atomicity/exactly-once, automatic re-formation/re-ingest, or GDPR/legal compliance. The historical independent-acceptance discrepancy (`142 passed + 3 scenario failures`) remains unresolved and was not rerun. Draft [PR #518](https://github.com/velantrian/velantrim-exocortex-crystal/pull/518) has a conflicting same-name `erasure_cascade_targets(parent_id, derived_id)` schema; do not combine without migration/unification review. Existing exact-main CI [46235582855](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46235582855) passed 9/9; it is not a local test run.

## 🛡️ Authority firewall

These are architecture invariants, not marketing language:

```text
retrieval match          != evidence
similarity               != identity
repetition               != corroboration
cross-document candidate != Canon relation
ranking                  != epistemic authority
candidate discovery      != candidate adjudication
NLI label                != proposition identity
NLI contradiction        != contradiction adjudication
RRTIC suspicion          != adjudicated relation
qualifier mismatch       != truth decision
evaluation pass          != runtime authorization
physical L3              != strict Canon
```

The retained RC-7 boundary remains **no automatic semantic matching**: cross-document candidates provide no automatic identity, evidence admission, contradiction adjudication or Canon promotion from retrieval.

## 🧠 How Crystal differs from common memory/retrieval patterns

This is an **architectural positioning matrix, not a leaderboard**. Different systems may solve different layers of the same larger problem.

| Approach | Primary emphasis | Crystal’s different emphasis |
|---|---|---|
| 📦 Classic vector RAG | retrieve relevant context for generation | relevance remains separate from evidence, identity and Canon authority |
| 🧠 Agent memory systems | preserve useful agent/user context | provenance, admission boundaries and auditable trusted-state transitions |
| 🕸 Graph / temporal-memory systems | represent relationships and evolving context | discovered relations remain candidates until explicit authority requirements are satisfied |
| 💠 Crystal | evidence-first local memory + Reader boundaries | local-first trusted-state separation, deny-safe authority and explicit research/runtime distinction |

Named external systems evolve. Dated, source-linked comparison context lives in the [Deep System Overview](./docs/OVERVIEW.md); this README intentionally avoids turning changing third-party products into permanent project truth.

## 🔬 Current research boundary

The post-RC-9 evidence chain is useful precisely because failed gates are preserved instead of marketed away:

```text
RC-9 lexical baseline
        ↓
Comparator v1
recall recovered · hard-negative discrimination FAIL
        ↓
NLI neutral-filter v1
leakage reduced · useful-recall safety FAIL
        ↓
architecture reassessment
relation-contract mismatch
        ↓
RRTIC-v1
contract-first · no runtime authorization
```

### 🧬 RRTIC-v1 — architecture contract, not runtime

The current Reader architecture includes the **Reader Retrieval Typed Inspection Contract v1 (RRTIC-v1)** as a bounded, model-free inspection contract. It does **not** authorize a semantic/NLI runtime provider, automatic adjudication, evidence admission or Canon writes.

RRTIC-v1 freezes typed relation suspicion and structural qualifier vocabulary. It does **not** provide a model, reranker, truth score, accept/reject policy or runtime authorization.

EPIS-001 is likewise a frozen architecture-only evidence-state observability contract. It does not create an Epistemic Router runtime or new evidence/Canon authority.

Current backlog and repository lifecycle state are intentionally **not hard-coded here**. Resolve them from live GitHub and the current status surfaces rather than treating a stable landing page as an operational ledger.

### ✅ Reviewer validation

**Current implemented Reader retrieval baseline:** **RC-9 deterministic lexical PRE-ADMISSION candidate discovery**.

The retained frozen RC-9 control records **Recall@5 `0.937500`**, **Precision@5 `0.187500`** and **MRR `0.895833`**, with classification `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.

```text
reader_core_rc6_long_context_strategy  = true
reader_core_rc7_cross_document_links   = true
reader_rc9_lexical_candidate_discovery = true
dedicated_reader_core                  = false
semantic_hybrid_reader_runtime         = false
rrtic_runtime_authorization            = false
```

These values are reviewer-facing compatibility and evidence anchors. They describe a bounded synthetic retrieval benchmark and implementation boundary — **not a measure of semantic correctness, epistemic validity or production-scale quality**.

## 🚫 What Crystal does **not** claim

Crystal does **not** claim:

- universal truth detection or zero hallucinations;
- automatic semantic equivalence or proposition identity;
- automatic corroboration, evidence admission or contradiction winner selection from retrieval;
- a semantic/hybrid/vector Reader runtime, Reader FTS, ANN/FAISS/HNSW or Reader vector database;
- an NLI runtime filter, CrossEncoder reranker or RRTIC runtime provider;
- an implemented EPIS/Epistemic Router runtime;
- a completed dedicated/full autonomous Reader;
- active PostgreSQL/pgvector Reader selection or automatic backend cutover;
- production-scale retrieval quality from bounded synthetic evaluation surfaces;
- legal, GDPR, security or supply-chain certification.

**NLnet decision (2026-10-09):** `NOT_SELECTED / NOT_AWARDED`; review completed. Submission remains recorded; no award, approved budget or payment commitment.

**Funding truth:** NLnet remains **submitted / not selected / not awarded**. Approximate **€50,000** is planning context only, not an approved budget, grant award or payment commitment.

## 🛠 Quickstart

```bash
git clone https://github.com/velantrian/velantrim-exocortex-crystal.git
cd velantrim-exocortex-crystal
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
python -m pytest -q
python scripts/eval_gate.py --out-dir eval-artifacts
```

The default runtime remains standard-library-first. Optional integrations expand the dependency or trust boundary and are not implied by the default setup.

## 📚 Where to read next

### 👤 Human

```text
README.md
   ↓
docs/OVERVIEW.md
   ↓
docs/ARCHITECTURE_OVERVIEW.md
   ↓
docs/ARCHITECTURE.md
   ↓
research / evidence as needed
```

### 🤖 AI / agents / automated auditors

```text
docs/ai/README.md
   ↓
AGENTS.md
   ↓
docs/status/implementation-manifest.json
   ↓
docs/STATUS.md + docs/IMPLEMENTATION_STATUS.md
   ↓
task-specific contracts / tests / exact CI
```

### 🔬 Validation / due diligence

```text
TEST_REPORT.md
   ↓
docs/STATUS.md
   ↓
eval/** + architecture contracts
   ↓
exact GitHub commit / CI evidence
```

### 📚 Key documents

- [Deep System Overview](./docs/OVERVIEW.md) — human architecture and research narrative
- [Architecture Overview](./docs/ARCHITECTURE_OVERVIEW.md) — compact technical architecture map
- [Full Architecture](./docs/ARCHITECTURE.md) — detailed contracts
- [Special for AI](./docs/ai/README.md) — deterministic agent entrypoint
- [Machine-readable implementation manifest](./docs/status/implementation-manifest.json) — exact capability/authorization fields
- [Current Status](./docs/STATUS.md) — current implementation/evidence state
- [TEST_REPORT](./TEST_REPORT.md) — verification evidence
- [Reviewer Guide](./docs/REVIEWER_GUIDE.md) — validation procedure
- [Roadmap](./ROADMAP.md) — future evidence-gated direction

<details>
<summary>📎 Historical compatibility / provenance anchors</summary>

These immutable anchors are preserved for audit compatibility. They are **historical evidence, not current repository HEAD**.

- Current signed **Reader architecture checkpoint:** `76a9493b8ba64b832472ef9bfc1f1c23ebe6654e` — RRTIC-v1 / PR #392. Later documentation or security merges do not redefine that architecture checkpoint.
- Historical signed **RC-9 merge:** `f8b7d7ea36625b6589a4cf02f12b94c5f98fdb61`.
- Historical RC-9 post-merge CI: `31594027040`.
- RC6 compatibility marker: `reader_core_rc6_long_context_strategy`.
- Retained RC-9 classification: `LEXICAL_BASELINE_EXPOSES_MEASURED_GAP`.
- Retained NLI evaluation classification: `NLI_NEUTRAL_FILTER_GATE_FAILED`.
- Larger Reader truth remains: `dedicated_reader_core=false`, `semantic_hybrid_reader_runtime=false`, `rrtic_runtime_authorization=false`.

For live repository HEAD, open PRs/issues and latest CI, resolve GitHub directly rather than this block.

</details>

## 🌍 Localization

Historical post-#519 checkpoint (2026-11-29): English is the primary source; [PR #520](https://github.com/velantrian/velantrim-exocortex-crystal/pull/520) records a source-first refresh of the root README and all 11 existing D1–D5 documents in each of the nine locale packs (`ar`, `de`, `es`, `fr`, `hi`, `it`, `ja`, `ru`, `zh-CN`) against `main@b663aa8eeb78569337b2353f0462fe230ea913cf`; all ten language scopes remain `IN_PROGRESS` for editorial review, with old `CURRENT` markers and hashes retained as provenance only. No native-speaker certification or Arabic RTL rendering was performed. See [Translation Status](./docs/TRANSLATION_STATUS.md). <!-- post-519-reconciliation: source=main@b663aa8eeb78569337b2353f0462fe230ea913cf; state=IN_PROGRESS; native_review=NOT_PERFORMED -->

### Current post-#520 publication checkpoint — 2026-11-30

- **Current base:** `main@383926ec7981462e60bad62c8334f1d5a5ede4e0`.
- **PR #520:** MERGED; final PR HEAD `8a8f8500ef3fd8c645d3c3d6f4df7a6017473741`. Exact-main [post-merge CI run 46332663042](https://github.com/velantrian/velantrim-exocortex-crystal/actions/runs/46332663042) completed **9/9 SUCCESS**.
- **Status distinction:** the documentation is published; English and all nine locale packs remain `IN_PROGRESS` for editorial review. No native-speaker certification was performed; Arabic RTL/bidi visual review is `NOT TESTED`.
- **Test distinction:** hosted CI includes the repository's test jobs; no local runtime suite was run for this documentation finalization.
- **Historical evidence:** `142 passed + 3 scenario failures` remains `UNRESOLVED`; it was not rerun or reclassified.
- **Boundaries:** this documentation work changes no runtime, SQLite schema, ESM, Guardian, TruthGate, Canon, or security/CI gate. PR #519 remains limited to explicit one-source lineage and bounded recovery; complete erasure, distributed atomicity, and GDPR compliance are not claimed.


## 🤝 Contributing and license

Changes must preserve authority boundaries, executable tests, coverage gates and truthful public claims. See [CONTRIBUTING](./CONTRIBUTING.md), [Governance](./GOVERNANCE.md) and [Security](./SECURITY.md).

License: [AGPL-3.0](./LICENSE).
