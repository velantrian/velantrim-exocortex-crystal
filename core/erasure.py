# core/erasure.py
# Velantrim ExoCortex — Right to Erasure (GDPR Art. 17)
#
# Physical deletion of a fact across all memory fabrics + accountability.
#
# Principle: deletion must be COMPLETE and PROVABLE at the same time.
#   Complete — the node disappears from L0 (cache), L1 (SQLite), L3 (canon: node + edges +
#             mentions), the L3 outbox (re-merge queue), evidence_spans
#             (source_uri/chunk_id/section provenance pointers), import_sessions
#             (session_id/source batch-provenance pointers), and the derived
#             normalized-ingest compatibility index. No personal data or dangling
#             references remain anywhere.
#   Provable — a content-free tombstone is written to erasure_log: fact_id, time,
#             reason, actor and the sha256 hash of the erased claim (not the claim itself). This is a
#             record of processing (Art. 30): one can prove WHAT and WHEN was
#             deleted without recreating what was erased (Art. 17).
#
# Ring Zero / VALUES_CORE are NOT deleted (invariant I6): these are system values,
# not personal data; deleting them would break the system.

import hashlib
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from core import audit, evidence
from core.l3_graph import get_l3_graph
from core.memory import (
    IMMUTABLE_FACT_IDS,
    ErasedFactError,
    ImmutableStateError,
    begin_fact_erasure,
    bind_or_validate_fact_lineage,
    clear_l3_write,
    delete_import_session_entries_for,
    get_fact,
    get_tombstone,
    get_tombstones,
    l3_projection_write_guard,
)
from core.normalized_ingest_index import remove_fact as remove_normalized_ingest_mapping
from core.provenance_chain import ProvenanceChain
from core.queue import get_outbox_queue

# Provenance edge: derived -DERIVED_FROM-> source. Marks that a fact is derived
# from another. Used by cascade deletion: erasing the source can also erase
# everything derived from it (GDPR Art. 17 — derived personal data).
REL_DERIVED_FROM = "DERIVED_FROM"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _hash_claim(claim: str) -> str:
    """Hash of the erased claim — proof without storing the content."""
    return "sha256:" + hashlib.sha256(claim.encode("utf-8")).hexdigest()


def record_derivation(derived_id: str, source_id: str) -> None:
    """Compatibility helper for trusted internal callers and tests.

    When both L1 facts exist, persist the immutable one-source relation first;
    the graph edge is only its L3 projection. L3-only legacy/orphan calls retain
    their historical edge behavior, but cannot drive future L1 cascades.
    """
    derived = get_fact(derived_id)
    source = get_fact(source_id)
    if derived is not None and source is not None:
        bind_or_validate_fact_lineage(derived_id, source_id)
        # Recording provenance is an L1 operation, not an admission decision.
        # A trusted gate path separately requests L3 projection.
        return
    graph = get_l3_graph()
    # The legacy graph-only path must serialize with the same L1 tombstone
    # reservation as cascade snapshotting. Otherwise an edge written after the
    # snapshot but before source-node deletion would be lost from recovery.
    with l3_projection_write_guard():
        if get_tombstone(derived_id) is not None or get_tombstone(source_id) is not None:
            raise ErasedFactError(
                "cannot record a derivation involving an erased fact"
            )
        graph.add_edge(
            derived_id, REL_DERIVED_FROM, source_id, {"at": _now()}
        )


def erase_fact(
    fact_id: str,
    *,
    reason: str = "data_subject_request",
    actor: str = "operator",
    cascade: bool = False,
    _visited: Optional[set] = None,
) -> Dict[str, Any]:
    """Erase one fact and, optionally, all transitive L1-lineage dependents.

    The SQLite erasure_log tombstone is committed in the same transaction that
    deletes the L1 row and snapshots L1 dependents. It is also the permanent
    write/projection fence for this ID. Fact IDs in fact_lineage intentionally
    survive deletion: A→B and B→C must remain traversable after an ordinary
    deletion of B. They may be garbage-collected only after the full reachable
    descendant closure is erased and no pending cascade/outbox can need it; this
    iteration retains them indefinitely (content-free IDs only).
    """
    if fact_id in IMMUTABLE_FACT_IDS:
        raise ImmutableStateError(
            f"erase_fact: '{fact_id}' is protected by Ring Zero (I6) and cannot be deleted"
        )
    visited = _visited if _visited is not None else set()
    if fact_id in visited:
        return {"fact_id": fact_id, "erased_now": False, "cascaded": []}
    visited.add(fact_id)
    graph = get_l3_graph()
    fact = get_fact(fact_id)
    l3_node = graph.get_fact(fact_id)

    evidence_removed = evidence.delete_evidence_for(fact_id)
    import_sessions_removed = delete_import_session_entries_for(fact_id)
    if fact is None:
        remove_normalized_ingest_mapping(fact_id)

    has_external_material = (
        l3_node is not None or bool(evidence_removed) or bool(import_sessions_removed)
    )
    (
        l1_removed,
        durable_dependents,
        tombstone,
        work_id,
        cascade_pending,
    ) = begin_fact_erasure(
        fact_id, reason=reason, actor=actor,
        has_external_material=has_external_material,
        cascade=cascade,
        # The provider runs after begin_fact_erasure acquires BEGIN IMMEDIATE.
        # Fenced lineage/L3 writers therefore either finish first and are
        # included, or observe the tombstone and cannot create a late edge.
        legacy_target_provider=lambda: (
            edge["source"]
            for edge in graph.incoming_edges(fact_id, REL_DERIVED_FROM)
        ),
    )
    if not l1_removed and not has_external_material and tombstone is None and not durable_dependents:
        return {
            "fact_id": fact_id, "erased_now": False,
            "l1_removed": False, "l3_removed": False,
            "evidence_removed": 0, "import_sessions_removed": 0,
            "reason": reason, "actor": actor, "content_hash": None,
            "erased_at": None,
        }

    # The L1 fence is already durable. Any projection which committed first is
    # removed below; projections arriving later observe the tombstone and fail.
    l3_removed = graph.erase_fact(fact_id)
    erased_now = l1_removed or l3_removed or bool(evidence_removed) or bool(import_sessions_removed)
    # A tombstone is installed by begin_fact_erasure; a pre-existing tombstone is
    # immutable. In case material existed solely outside L1, that helper installs it.
    tombstone = get_tombstone(fact_id) or tombstone
    audit.append_event("erase", fact_id, {
        "reason": reason, "actor": actor,
        "content_hash": (tombstone or {}).get("content_hash"),
        "erased_now": erased_now})
    ProvenanceChain().append(
        fact_id=fact_id, event_type="erase",
        from_state=(fact.get("epistemic_state", "") if fact else ""),
        to_state="erased", payload_str=((tombstone or {}).get("content_hash") or ""),
        actor=actor, reason=reason)
    receipt: Dict[str, Any] = {
        "fact_id": fact_id,
        "erased_now": erased_now,
        "l1_removed": l1_removed,
        "l3_removed": l3_removed,
        "evidence_removed": evidence_removed,
        "import_sessions_removed": import_sessions_removed,
        "reason": reason,
        "actor": actor,
        "content_hash": (tombstone or {}).get("content_hash"),
        "erased_at": (tombstone or {}).get("erased_at", _now()),
    }
    if cascade_pending:
        # begin_fact_erasure returned the durable union of L1 lineage and the
        # legacy L3-only target snapshot, including targets saved by an earlier
        # ordinary erase before the node/edges were removed.
        derived_ids = list(dict.fromkeys(durable_dependents))
        cascaded = []
        for derived_id in derived_ids:
            if derived_id in visited or derived_id in IMMUTABLE_FACT_IDS:
                continue
            cascaded.append(erase_fact(
                derived_id, reason=f"cascade_from:{fact_id}", actor=actor,
                cascade=True, _visited=visited))
        receipt["cascaded"] = cascaded
    # For cascade jobs this is deliberately last: if any descendant fails,
    # this parent's versioned cleanup intent remains available for restart drain.
    if work_id is not None:
        clear_l3_write(fact_id, work_id)
        get_outbox_queue().clear(fact_id, work_id)
    return receipt

def is_erased(fact_id: str) -> bool:
    """True if a tombstone exists for the fact (it was erased)."""
    return get_tombstone(fact_id) is not None


def erasure_log() -> List[Dict[str, Any]]:
    """
    Log of all deletions (Art. 30, record of processing). Content-free:
    contains fact_id / time / reason / actor / hash, but no personal data.
    """
    return get_tombstones()
