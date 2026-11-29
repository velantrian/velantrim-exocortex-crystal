"""Acceptance regressions for Crystal Issue #504.

All records are synthetic and isolated by tests/conftest.py.
"""
import sqlite3
import threading

import pytest

from core.erasure import erase_fact, is_erased
from core.l3_graph import get_l3_graph, reset_l3_graph
from core.memory import (
    LineageConflictError,
    LineageSourceUnavailableError,
    ack_l3_write,
    begin_fact_erasure,
    enqueue_l3_write,
    get_fact,
    get_fact_lineage,
    get_tombstone,
    pending_l3_write_entries,
    pending_l3_writes,
    project_fact_to_l3,
    store_fact,
)


def _seed(fact_id, claim, *, source_id=None, state="Validated"):
    fact = {
        "fact_id": fact_id,
        "claim": claim,
        "source": "synthetic",
        "epistemic_state": state,
        "claim_type": "OPINION",
        "source_status": "USER_REPORTED",
    }
    store_fact(fact, derived_from_fact_id=source_id)
    return fact


def _edge_count(graph, src, rel="DERIVED_FROM", dst=None):
    return sum(
        1 for edge in graph.get_edges(src, rel)
        if dst is None or edge["target"] == dst
    )


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"old_fact_id": ""}, "old_fact_id"),
        ({"new_fact": {}}, "new_fact.fact_id"),
        ({"new_fact": {"fact_id": "validation-old"}}, "must be distinct"),
        ({"source_dependency_confirmed": 1}, "must be a boolean"),
        ({"actor": "  "}, "actor must be"),
        ({"reason": "  "}, "reason must be"),
        ({"reason": "x" * 501}, "reason must be"),
    ],
)
def test_issue504_curator_supersede_validates_request_fields(changes, message):
    from core import review

    request = {
        "old_fact_id": "validation-old",
        "new_fact": {"fact_id": "validation-new"},
        "actor": "synthetic-curator",
        "reason": "explicit synthetic decision",
        "source_dependency_confirmed": False,
    }
    request.update(changes)
    with pytest.raises(ValueError, match=message):
        review.supersede(**request)


def test_issue504_curator_supersede_refuses_racing_preexisting_replacement(
    monkeypatch,
):
    from core import review

    source = _seed("race-existing-source", "I think this source is validated.")
    claim = "I think this replacement already exists independently."
    _seed("race-existing-child", claim)
    real_get_fact = review.get_fact
    hidden = False

    def hide_once(fact_id):
        nonlocal hidden
        if fact_id == "race-existing-child" and not hidden:
            hidden = True
            return None
        return real_get_fact(fact_id)

    monkeypatch.setattr(review, "get_fact", hide_once)
    result = review.supersede(
        source["fact_id"],
        {
            "fact_id": "race-existing-child",
            "claim": claim,
            "source": "synthetic-curator-action",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="refuse a replacement that won the insert race",
        source_dependency_confirmed=False,
    )
    assert result["superseded"] is False
    assert result["reason"] == "replacement fact already exists"
    assert get_fact("race-existing-child")["epistemic_state"] == "Validated"
    assert get_fact(source["fact_id"])["epistemic_state"] == "Validated"


def test_issue504_curator_supersede_detects_disappeared_candidate(monkeypatch):
    from core import review

    source = _seed("disappeared-source", "I think this source is validated.")
    real_get_fact = review.get_fact
    candidate_reads = 0

    def hide_candidate(fact_id):
        nonlocal candidate_reads
        if fact_id == "disappeared-child":
            candidate_reads += 1
            if candidate_reads <= 2:
                return None
        return real_get_fact(fact_id)

    monkeypatch.setattr(review, "get_fact", hide_candidate)
    result = review.supersede(
        source["fact_id"],
        {
            "fact_id": "disappeared-child",
            "claim": "I think this staged replacement disappears from its reader.",
            "source": "synthetic-curator-action",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="exercise candidate recheck",
        source_dependency_confirmed=False,
    )
    assert result["superseded"] is False
    assert result["reason"] == "replacement candidate disappeared"
    assert get_fact("disappeared-child")["epistemic_state"] == "Observed"


def test_issue504_curator_supersede_returns_gate_rejection(monkeypatch):
    from core import review

    source = _seed("gate-reject-source", "I think this source is validated.")
    monkeypatch.setattr(
        review, "guardian", lambda *_args, **_kwargs: (False, "synthetic deny")
    )
    result = review.supersede(
        source["fact_id"],
        {
            "fact_id": "gate-reject-child",
            "claim": "I think this candidate should remain pending.",
            "source": "synthetic-curator-action",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="exercise the admission rejection path",
        source_dependency_confirmed=False,
    )
    assert result["superseded"] is False
    assert result["reason"] == "replacement rejected by TruthGate: synthetic deny"
    assert get_fact("gate-reject-child")["epistemic_state"] == "Observed"
    assert get_fact(source["fact_id"])["epistemic_state"] == "Validated"


@pytest.mark.parametrize("changed", ["source", "replacement"])
def test_issue504_curator_supersede_rechecks_snapshots_before_staging(
    monkeypatch, changed
):
    from core import review

    source_id = f"snapshot-{changed}-source"
    child_id = f"snapshot-{changed}-child"
    _seed(source_id, "I think this source is validated.")
    real_get_fact = review.get_fact
    reads = {source_id: 0, child_id: 0}

    def mutate_snapshot(fact_id):
        record = real_get_fact(fact_id)
        if fact_id in reads:
            reads[fact_id] += 1
            if changed == "source" and fact_id == source_id and reads[fact_id] == 2:
                return None
            if (
                changed == "replacement"
                and fact_id == child_id
                and reads[fact_id] == 3
            ):
                return {**record, "epistemic_state": "Validated"}
        return record

    monkeypatch.setattr(review, "get_fact", mutate_snapshot)
    result = review.supersede(
        source_id,
        {
            "fact_id": child_id,
            "claim": f"I think this candidate detects a changed {changed}.",
            "source": "synthetic-curator-action",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="exercise the pre-staging CAS recheck",
        source_dependency_confirmed=False,
    )
    assert result["superseded"] is False
    if changed == "source":
        assert result["reason"] == "source or replacement changed before decision staging"
    else:
        assert result["reason"] == "replacement candidate changed before decision staging"
    assert get_fact(child_id)["epistemic_state"] == "Observed"


def test_issue504_curator_supersede_rejects_candidate_changed_during_guardian(
    monkeypatch,
):
    from core import review
    from core.memory import update_fact
    from core.review_decision_store import get_review_decision

    source_id = "guardian-race-source"
    child_id = "guardian-race-child"
    _seed(source_id, "I think the source is independently validated.")
    original_claim = "I think this candidate is what Guardian will review."
    changed_claim = "I think a concurrent edit replaces the reviewed claim."

    def edit_during_guardian(_facts_pack, _trace):
        assert update_fact(child_id, claim=changed_claim)
        return True, "synthetic admission pass"

    monkeypatch.setattr(review, "guardian", edit_during_guardian)
    result = review.supersede(
        source_id,
        {
            "fact_id": child_id,
            "claim": original_claim,
            "source": "synthetic-curator-action",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="reject a claim changed during admission",
        source_dependency_confirmed=True,
    )

    assert result["superseded"] is False
    assert result["reason"] == (
        "replacement candidate revision changed after admission gates"
    )
    assert get_fact(child_id)["claim"] == changed_claim
    assert get_fact(child_id)["epistemic_state"] == "Observed"
    assert get_fact(source_id)["epistemic_state"] == "Validated"
    assert get_fact_lineage(child_id) is None
    assert get_review_decision(result["decision_id"]) is None


def test_issue504_curator_supersede_reports_journal_staging_conflict(monkeypatch):
    from core import review

    source = _seed("stage-conflict-source", "I think this source is validated.")
    monkeypatch.setattr(
        review,
        "stage_review_decision",
        lambda **_kwargs: {
            "ok": False,
            "created": False,
            "reason": "synthetic journal CAS conflict",
        },
    )
    result = review.supersede(
        source["fact_id"],
        {
            "fact_id": "stage-conflict-child",
            "claim": "I think this replacement cannot be committed.",
            "source": "synthetic-curator-action",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        actor="synthetic-curator",
        reason="exercise journal conflict response",
        source_dependency_confirmed=False,
    )
    assert result["superseded"] is False
    assert result["reason"] == "synthetic journal CAS conflict"
    assert get_fact(source["fact_id"])["epistemic_state"] == "Validated"
    assert get_fact("stage-conflict-child")["epistemic_state"] == "Observed"


def test_issue504_decision_journal_lineage_guards():
    from core.compliance import restrict_processing
    from core.review_decision_store import stage_review_decision

    def stage(candidate_id, source_id, *, decision_id):
        candidate = get_fact(candidate_id)
        source = get_fact(source_id)
        target_revision = source["revision"] if source is not None else 0
        return stage_review_decision(
            decision_id=decision_id,
            fact_id=candidate_id,
            expected_revision=candidate["revision"],
            expected_state="Observed",
            candidate_path=("Validated",),
            event="curator_supersede",
            audit_detail={"actor": "synthetic-curator"},
            target_transitions=({
                "fact_id": source_id,
                "expected_revision": target_revision,
                "expected_state": "Validated",
                "path": ("Contradicted",),
            },),
            lineage_edge={
                "derived_fact_id": candidate_id,
                "source_fact_id": source_id,
            },
        )

    target = {
        "fact_id": "lineage-shape-target",
        "expected_revision": 0,
        "expected_state": "Validated",
        "path": ("Contradicted",),
    }
    base = {
        "decision_id": "lineage-shape-decision",
        "fact_id": "lineage-shape-candidate",
        "expected_revision": 0,
        "expected_state": "Observed",
        "candidate_path": ("Validated",),
        "event": "curator_supersede",
        "audit_detail": {},
        "target_transitions": (target,),
    }
    with pytest.raises(ValueError, match="must belong to its candidate"):
        stage_review_decision(
            **base,
            lineage_edge={
                "derived_fact_id": "different-candidate",
                "source_fact_id": "lineage-shape-target",
            },
        )
    with pytest.raises(ValueError, match="must be a decision target"):
        stage_review_decision(
            **base,
            lineage_edge={
                "derived_fact_id": "lineage-shape-candidate",
                "source_fact_id": "not-a-target",
            },
    )

    _seed("lineage-absent-candidate", "I think this candidate is observed.", state="Observed")
    absent = stage(
        "lineage-absent-candidate", "lineage-absent-source",
        decision_id="lineage-absent-decision",
    )
    assert absent["ok"] is False
    assert absent["reason"] == "lineage source is absent or erased"

    restricted_source = _seed(
        "lineage-restricted-source", "I think this source is synthetic."
    )
    _seed("lineage-restricted-candidate", "I think this candidate is observed.", state="Observed")
    restrict_processing(
        restricted_source["fact_id"], reason="synthetic restriction", actor="test"
    )
    restricted = stage(
        "lineage-restricted-candidate", restricted_source["fact_id"],
        decision_id="lineage-restricted-decision",
    )
    assert restricted["ok"] is False
    assert restricted["reason"] == "lineage source is restricted"

    _seed("lineage-existing-source", "I think the original lineage target exists.")
    requested_source = _seed(
        "lineage-requested-source", "I think the new lineage target exists."
    )
    _seed(
        "lineage-existing-candidate",
        "I think this candidate already has a different source.",
        source_id="lineage-existing-source",
        state="Observed",
    )
    changed = stage(
        "lineage-existing-candidate", requested_source["fact_id"],
        decision_id="lineage-existing-conflict-decision",
    )
    assert changed["ok"] is False
    assert changed["reason"] == "candidate lineage changed concurrently"


def test_issue504_lineage_validation_and_outbox_guards():
    """Invalid provenance/admission requests fail closed without side effects."""
    from core.memory import (
        ErasedFactError,
        LineageError,
        LineageProjectionPending,
        LineageSourceUnavailableError,
        add_edge_for_live_facts,
        ack_l3_write,
        bind_or_validate_fact_lineage,
        enqueue_l3_write,
        get_derived_fact_ids,
        transition_esm_if_unchanged,
    )
    from core.l3_graph import MockL3Graph

    _seed("validation-source", "I think the lineage source is valid.")
    _seed("validation-other", "I think this is a different source.")
    child = _seed(
        "validation-child", "I think this child is pending.",
        source_id="validation-source", state="Observed",
    )

    with pytest.raises(LineageError, match="cannot be derived from itself"):
        store_fact(
            {"fact_id": "self-derived", "claim": "self", "source": "test"},
            derived_from_fact_id="self-derived",
        )
    with pytest.raises(LineageConflictError):
        store_fact(
            {**child, "source": "synthetic"},
            derived_from_fact_id="validation-other",
        )

    with pytest.raises(ValueError, match="only accompany Validated"):
        transition_esm_if_unchanged(
            get_fact("validation-source"), "Contradicted", enqueue_l3=True
        )
    assert get_fact("validation-source")["epistemic_state"] == "Validated"

    with pytest.raises(LineageError, match="distinct derived and source"):
        bind_or_validate_fact_lineage("", "validation-source")
    with pytest.raises(LineageError, match="is absent"):
        bind_or_validate_fact_lineage("missing-derived", "validation-source")
    with pytest.raises(LineageError, match="already Validated"):
        bind_or_validate_fact_lineage(
            "validation-child", "validation-source", enqueue_l3=True
        )
    with pytest.raises(LineageSourceUnavailableError):
        bind_or_validate_fact_lineage("validation-child", "missing-source")
    assert get_derived_fact_ids("validation-source") == ["validation-child"]

    erased_child = _seed("validation-erased-child", "I think this will be erased.")
    erase_fact("validation-erased-child")
    with pytest.raises(ErasedFactError):
        bind_or_validate_fact_lineage(
            "validation-erased-child", "validation-source"
        )
    with pytest.raises(ErasedFactError):
        store_fact({**erased_child, "source": "synthetic"})

    store_fact({
        "fact_id": "validation-outbox-erased",
        "claim": "I think this outbox item is erasable.",
        "source": "synthetic",
    })
    erase_fact("validation-outbox-erased")
    enqueue_l3_write("validation-outbox-erased")
    assert "validation-outbox-erased" not in pending_l3_writes()
    assert ack_l3_write("anything", "") is False

    pending_source = _seed(
        "projection-pending-source", "I think this source is not in L3 yet."
    )
    pending_child = _seed(
        "projection-pending-child", "I think this child awaits the source.",
        source_id=pending_source["fact_id"],
    )
    graph = MockL3Graph()
    with pytest.raises(LineageProjectionPending, match="no L3 node yet"):
        from core.memory import project_fact_to_l3
        project_fact_to_l3(pending_child["fact_id"], graph)
    with pytest.raises(LineageProjectionPending, match="edge endpoint"):
        add_edge_for_live_facts(
            graph, pending_source["fact_id"], "TEST_EDGE",
            pending_child["fact_id"],
        )


def test_issue504_erasure_cycle_terminates_and_hashes_without_content():
    """Durable ID cycles terminate cascade traversal; erasure hashes are one-way."""
    import hashlib
    from core.erasure import _hash_claim
    from core.memory import bind_or_validate_fact_lineage

    assert _hash_claim("synthetic private text") == (
        "sha256:" + hashlib.sha256(b"synthetic private text").hexdigest()
    )
    _seed("cycle-a", "I think cycle A is synthetic.")
    _seed("cycle-b", "I think cycle B is synthetic.", source_id="cycle-a")
    bind_or_validate_fact_lineage("cycle-a", "cycle-b")

    receipt = erase_fact("cycle-a", cascade=True)
    assert is_erased("cycle-a") and is_erased("cycle-b")
    assert receipt["cascaded"][0]["fact_id"] == "cycle-b"
    assert receipt["cascaded"][0]["cascaded"] == []
    assert erase_fact(
        "cycle-a", cascade=True, _visited={"cycle-a"}
    ) == {"fact_id": "cycle-a", "erased_now": False, "cascaded": []}


def test_issue504_ingest_saved_before_erasure_fence_is_cascaded(monkeypatch):
    """If the child L1+lineage write wins, cascade sees and deletes it."""
    source = _seed("race-source", "I think the source is useful.")
    graph = get_l3_graph()
    graph.merge_fact(source)

    import core.ingest as ingest_mod
    real_project = ingest_mod.project_fact_to_l3
    entered = threading.Event()
    resume = threading.Event()

    def pause_before_projection(*args, **kwargs):
        # ingest has already committed the child row and its lineage at this point.
        entered.set()
        assert resume.wait(10)
        return real_project(*args, **kwargs)

    monkeypatch.setattr(ingest_mod, "project_fact_to_l3", pause_before_projection)
    result_box = {}
    error_box = {}

    def do_ingest():
        try:
            result_box["result"] = ingest_mod.ingest(
                "I think the dependent fact is useful.", fact_id="race-child",
                claim_type="OPINION", derived_from_fact_id="race-source",
            )
        except Exception as exc:  # surfaced below without hiding thread failures
            error_box["error"] = exc

    worker = threading.Thread(target=do_ingest, daemon=True)
    worker.start()
    assert entered.wait(10)
    assert get_fact_lineage("race-child")["source_fact_id"] == "race-source"

    receipt = erase_fact("race-source", cascade=True)
    resume.set()
    worker.join(10)
    assert not worker.is_alive()
    assert not error_box
    assert receipt["erased_now"]
    assert is_erased("race-child")
    assert get_fact("race-child") is None
    assert graph.get_fact("race-child") is None
    assert pending_l3_writes() == []


def test_issue504_erasure_fence_wins_before_dependent_ingest():
    """Once deletion commits its fence, a derived write must fail without effects."""
    source = _seed("fenced-source", "I think this source can be erased.")
    get_l3_graph().merge_fact(source)
    erase_fact("fenced-source", cascade=True)

    import core.ingest as ingest_mod
    with pytest.raises(LineageSourceUnavailableError):
        ingest_mod.ingest(
            "I think a late dependent should be refused.", fact_id="late-child",
            claim_type="OPINION", derived_from_fact_id="fenced-source",
        )
    assert get_fact("late-child") is None
    assert get_l3_graph().get_fact("late-child") is None
    assert pending_l3_writes() == []


def test_issue504_erased_intermediate_keeps_l1_chain_for_later_cascade():
    """A→B, B→C survives ordinary B deletion so cascade A still reaches C."""
    a = _seed("chain-A", "I think A is the original fact.")
    b = _seed("chain-B", "I think B is derived.", source_id="chain-A")
    c = _seed("chain-C", "I think C is derived.", source_id="chain-B")
    independent = _seed("chain-independent", "I think this is unrelated.")
    graph = get_l3_graph()
    for item in (a, b, c, independent):
        graph.merge_fact(item)
    graph.add_edge("chain-B", "DERIVED_FROM", "chain-A", {"at": get_fact_lineage("chain-B")["created_at"]})
    graph.add_edge("chain-C", "DERIVED_FROM", "chain-B", {"at": get_fact_lineage("chain-C")["created_at"]})

    erase_fact("chain-B", cascade=False)
    assert get_fact("chain-C") is not None
    assert get_fact_lineage("chain-B")["source_fact_id"] == "chain-A"
    assert get_fact_lineage("chain-C")["source_fact_id"] == "chain-B"

    receipt = erase_fact("chain-A", cascade=True)
    assert is_erased("chain-C")
    assert get_fact("chain-C") is None
    assert graph.get_fact("chain-C") is None
    assert get_fact("chain-independent") is not None
    assert graph.get_fact("chain-independent") is not None
    assert {item["fact_id"] for item in receipt["cascaded"]} == {"chain-B"}
    assert get_fact_lineage("chain-C")["source_fact_id"] == "chain-B"


def _reopen_test_l3(monkeypatch, tmp_path):
    reset_l3_graph()
    monkeypatch.setenv("VELANTRIM_L3_BACKEND", "sqlite")
    monkeypatch.setenv("VELANTRIM_L3_PATH", str(tmp_path / "issue504-l3.sqlite"))
    return get_l3_graph()


def test_issue504_legacy_l3_targets_survive_ordinary_erase_for_later_cascade(
    monkeypatch, tmp_path
):
    """An ordinary erase snapshots legacy L3 edges for a later cascade request."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("legacy-target-source", "I think this old source is synthetic.")
    dependent = _seed(
        "legacy-target-child", "I think this legacy dependent is synthetic."
    )
    control = _seed("legacy-target-control", "I think this control is independent.")
    for fact in (source, dependent, control):
        graph.merge_fact(fact)
    graph.add_edge(
        dependent["fact_id"], "DERIVED_FROM", source["fact_id"], {"at": "synthetic"}
    )

    erase_fact(source["fact_id"], cascade=False)
    assert graph.get_fact(source["fact_id"]) is None
    assert get_fact(dependent["fact_id"]) is not None
    from core import memory
    with sqlite3.connect(memory.SQLITE_PATH) as conn:
        targets = conn.execute(
            "SELECT dependent_fact_id FROM erasure_cascade_targets "
            "WHERE source_fact_id = ?",
            (source["fact_id"],),
        ).fetchall()
    assert targets == [(dependent["fact_id"],)]

    receipt = erase_fact(source["fact_id"], cascade=True)
    assert receipt["cascaded"][0]["fact_id"] == dependent["fact_id"]
    assert is_erased(dependent["fact_id"])
    assert get_fact(dependent["fact_id"]) is None
    assert get_fact(control["fact_id"]) is not None
    assert graph.get_fact(control["fact_id"]) is not None
    graph.close()


def test_issue504_legacy_l3_cascade_targets_resume_after_root_node_deletion(
    monkeypatch, tmp_path
):
    """A durable target snapshot recovers a legacy cascade after graph deletion."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("legacy-restart-source", "I think this restart root is synthetic.")
    dependent = _seed(
        "legacy-restart-child", "I think this legacy child depends on the root."
    )
    control = _seed("legacy-restart-control", "I think this control is independent.")
    for fact in (source, dependent, control):
        graph.merge_fact(fact)
    graph.add_edge(
        dependent["fact_id"], "DERIVED_FROM", source["fact_id"], {"at": "synthetic"}
    )
    real_erase = graph.erase_fact

    def delete_root_then_crash(fact_id):
        result = real_erase(fact_id)
        if fact_id == source["fact_id"]:
            raise RuntimeError("synthetic interruption after root graph deletion")
        return result

    monkeypatch.setattr(graph, "erase_fact", delete_root_then_crash)
    with pytest.raises(RuntimeError, match="after root graph deletion"):
        erase_fact(source["fact_id"], cascade=True)
    assert graph.get_fact(source["fact_id"]) is None
    assert graph.get_fact(dependent["fact_id"]) is not None
    from core import memory
    with sqlite3.connect(memory.SQLITE_PATH) as conn:
        target = conn.execute(
            "SELECT dependent_fact_id FROM erasure_cascade_targets "
            "WHERE source_fact_id = ?",
            (source["fact_id"],),
        ).fetchone()
    assert target == (dependent["fact_id"],)
    assert any(
        item["fact_id"] == source["fact_id"] and item["cascade"] == 1
        for item in pending_l3_write_entries()
    )
    graph.close()

    graph = _reopen_test_l3(monkeypatch, tmp_path)
    from core.pipeline import drain_l3_outbox
    drain_l3_outbox(graph)
    assert is_erased(dependent["fact_id"])
    assert get_fact(dependent["fact_id"]) is None
    assert graph.get_fact(dependent["fact_id"]) is None
    assert get_fact(control["fact_id"]) is not None
    assert graph.get_fact(control["fact_id"]) is not None
    assert pending_l3_write_entries() == []
    graph.close()


@pytest.mark.parametrize("erase_source_before_drain", [False, True])
def test_issue504_outbox_repairs_node_and_edge_after_reopen(
    monkeypatch, tmp_path, erase_source_before_drain
):
    """A node-success/edge-failure survives L1+L3 reopen; erased sources never return."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("outbox-source", "I think this source survives.")
    graph.merge_fact(source)
    _seed("outbox-child", "I think this child depends on source.", source_id="outbox-source")
    enqueue_l3_write("outbox-child")

    monkeypatch.setattr(
        graph, "add_edge",
        lambda *_a, **_kw: (_ for _ in ()).throw(RuntimeError("synthetic edge outage")),
    )
    with pytest.raises(RuntimeError, match="synthetic edge outage"):
        project_fact_to_l3("outbox-child", graph, truth_status="UNVERIFIED")
    assert graph.get_fact("outbox-child") is not None  # node commit preceded edge failure
    assert "outbox-child" in pending_l3_writes()  # admitted projection is durable
    graph.close()

    # Re-open the same on-disk L3 file and use the regular pipeline outbox drain.
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    if erase_source_before_drain:
        erase_fact("outbox-source", cascade=False)
        assert graph.get_fact("outbox-source") is None

    from core.pipeline import drain_l3_outbox
    healed = drain_l3_outbox(graph)
    assert pending_l3_writes() == []
    assert graph.get_fact("outbox-child") is not None
    if erase_source_before_drain:
        assert get_tombstone("outbox-source") is not None
        assert graph.get_fact("outbox-source") is None
        assert _edge_count(graph, "outbox-child") == 0
    else:
        assert healed == 1
        assert _edge_count(graph, "outbox-child", dst="outbox-source") == 1
    graph.close()


def test_issue504_repeat_ingest_has_one_l1_and_sqlite_l3_relation(monkeypatch, tmp_path):
    """Same-source retries are idempotent; changing source is rejected."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("repeat-source", "I think the source is stable.")
    other = _seed("other-source", "I think this is another source.")
    graph.merge_fact(source)
    graph.merge_fact(other)

    import core.ingest as ingest_mod
    first = ingest_mod.ingest(
        "I think the derived claim is stable.", fact_id="repeat-child",
        claim_type="OPINION", derived_from_fact_id="repeat-source",
    )
    assert first["accepted"]
    second = ingest_mod.ingest(
        "I think the derived claim is stable.", fact_id="repeat-child",
        claim_type="OPINION", derived_from_fact_id="repeat-source",
    )
    assert second["accepted"] and second["duplicate"]
    with pytest.raises(LineageConflictError):
        ingest_mod.ingest(
            "I think the derived claim is stable.", fact_id="repeat-child",
            claim_type="OPINION", derived_from_fact_id="other-source",
        )

    assert get_fact_lineage("repeat-child")["source_fact_id"] == "repeat-source"
    from core import memory
    with sqlite3.connect(memory.SQLITE_PATH) as conn:
        assert conn.execute(
            "SELECT COUNT(*) FROM fact_lineage WHERE derived_fact_id = ?",
            ("repeat-child",),
        ).fetchone()[0] == 1
    with sqlite3.connect(graph._conn.execute("PRAGMA database_list").fetchone()[2]) as conn:
        assert conn.execute(
            "SELECT COUNT(*) FROM edges WHERE src = ? AND rel_type = ? AND dst = ?",
            ("repeat-child", "DERIVED_FROM", "repeat-source"),
        ).fetchone()[0] == 1

    independent = ingest_mod.ingest(
        "I think this preexisting fact is independent.",
        fact_id="repeat-independent-child",
        claim_type="OPINION",
    )
    assert independent["accepted"]
    with pytest.raises(LineageConflictError, match="retroactively"):
        ingest_mod.ingest(
            "I think this preexisting fact is independent.",
            fact_id="repeat-independent-child",
            claim_type="OPINION",
            derived_from_fact_id="repeat-source",
        )
    assert get_fact_lineage("repeat-independent-child") is None
    assert get_fact("repeat-independent-child")["epistemic_state"] == "Validated"

    with pytest.raises(LineageConflictError, match="cannot assign provenance retroactively"):
        store_fact(
            get_fact("repeat-independent-child"),
            derived_from_fact_id="repeat-source",
        )
    assert get_fact_lineage("repeat-independent-child") is None
    graph.close()


def test_issue504_user_metadata_cannot_assign_fact_lineage():
    """Only the trusted explicit argument can create a deletion relationship."""
    source = _seed("metadata-source", "I think this source is unrelated by default.")
    graph = get_l3_graph()
    graph.merge_fact(source)

    import core.ingest as ingest_mod
    result = ingest_mod.ingest(
        "I think metadata alone does not make this derived.",
        fact_id="metadata-child",
        claim_type="OPINION",
        metadata={
            "derived_from_fact_id": "metadata-source",
            "source_fact_id": "metadata-source",
        },
    )

    assert result["accepted"]
    assert get_fact_lineage("metadata-child") is None
    assert _edge_count(graph, "metadata-child") == 0


def test_issue504_migrates_existing_sqlite_v4_and_preserves_fact(monkeypatch, tmp_path):
    """Opening populated v4 storage adds lineage and versioned outbox state."""
    from core import memory
    db_path = tmp_path / "existing-v4.sqlite"
    monkeypatch.setattr(memory, "SQLITE_PATH", str(db_path))
    memory._L0.clear()
    store_fact({
        "fact_id": "legacy-v4", "claim": "I think this v4 row must survive.",
        "source": "synthetic", "epistemic_state": "Validated",
        "claim_type": "OPINION", "source_status": "USER_REPORTED",
    })
    enqueue_l3_write("legacy-v4")
    with sqlite3.connect(db_path) as conn:
        conn.execute("DROP TABLE fact_lineage")
        conn.execute("ALTER TABLE l3_outbox RENAME TO l3_outbox_new")
        conn.execute(
            "CREATE TABLE l3_outbox (fact_id TEXT PRIMARY KEY, enqueued_at TEXT NOT NULL)"
        )
        conn.execute(
            "INSERT INTO l3_outbox (fact_id, enqueued_at) "
            "SELECT fact_id, enqueued_at FROM l3_outbox_new"
        )
        conn.execute("DROP TABLE l3_outbox_new")
        conn.execute("PRAGMA user_version = 4")
    memory._L0.clear()

    restored = get_fact("legacy-v4")  # lazy open executes the v4→v7 migration
    assert restored["claim"] == "I think this v4 row must survive."
    assert restored["epistemic_state"] == "Validated"
    with sqlite3.connect(db_path) as conn:
        assert conn.execute("PRAGMA user_version").fetchone()[0] == 7
        assert conn.execute(
            "SELECT COUNT(*) FROM facts WHERE fact_id = ?", ("legacy-v4",)
        ).fetchone()[0] == 1
        assert conn.execute(
            "SELECT COUNT(*) FROM fact_lineage"
        ).fetchone()[0] == 0
        assert conn.execute(
            "SELECT COUNT(*) FROM erasure_cascade_targets"
        ).fetchone()[0] == 0
        outbox = conn.execute(
            "SELECT work_id, cascade FROM l3_outbox WHERE fact_id = ?",
            ("legacy-v4",),
        ).fetchone()
        assert outbox[0] and outbox[1] == 0


def test_issue504_migrates_v5_outbox_rows_to_versioned_work(monkeypatch, tmp_path):
    """The v5 outbox work survives migration and receives a fresh work token."""
    from core import memory

    db_path = tmp_path / "existing-v5.sqlite"
    monkeypatch.setattr(memory, "SQLITE_PATH", str(db_path))
    memory._L0.clear()
    store_fact({
        "fact_id": "legacy-v5", "claim": "I think this v5 row must survive.",
        "source": "synthetic", "epistemic_state": "Validated",
        "claim_type": "OPINION", "source_status": "USER_REPORTED",
    })
    enqueue_l3_write("legacy-v5")

    # Model the v5 outbox layout while preserving the pending work item.
    with sqlite3.connect(db_path) as conn:
        conn.execute("ALTER TABLE l3_outbox RENAME TO l3_outbox_v6")
        conn.execute(
            "CREATE TABLE l3_outbox (fact_id TEXT PRIMARY KEY, enqueued_at TEXT NOT NULL)"
        )
        conn.execute(
            "INSERT INTO l3_outbox (fact_id, enqueued_at) "
            "SELECT fact_id, enqueued_at FROM l3_outbox_v6"
        )
        conn.execute("DROP TABLE l3_outbox_v6")
        conn.execute("PRAGMA user_version = 5")

    memory._L0.clear()
    restored = get_fact("legacy-v5")
    assert restored["claim"] == "I think this v5 row must survive."
    with sqlite3.connect(db_path) as conn:
        assert conn.execute("PRAGMA user_version").fetchone()[0] == 7
        row = conn.execute(
            "SELECT work_id, cascade FROM l3_outbox WHERE fact_id = ?",
            ("legacy-v5",),
        ).fetchone()
    assert row[0]
    assert row[1] == 0


def test_issue504_migrates_v6_to_v7_and_preserves_pending_work(monkeypatch, tmp_path):
    """The v6→v7 migration adds cascade snapshots without replacing outbox work."""
    from core import memory

    db_path = tmp_path / "existing-v6.sqlite"
    monkeypatch.setattr(memory, "SQLITE_PATH", str(db_path))
    memory._L0.clear()
    store_fact({
        "fact_id": "legacy-v6", "claim": "I think this v6 row must survive.",
        "source": "synthetic", "epistemic_state": "Validated",
        "claim_type": "OPINION", "source_status": "USER_REPORTED",
    })
    enqueue_l3_write("legacy-v6")
    with sqlite3.connect(db_path) as conn:
        work_before = conn.execute(
            "SELECT work_id, cascade FROM l3_outbox WHERE fact_id = ?",
            ("legacy-v6",),
        ).fetchone()
        conn.execute("DROP TABLE erasure_cascade_targets")
        conn.execute("PRAGMA user_version = 6")

    memory._L0.clear()
    restored = get_fact("legacy-v6")
    assert restored["claim"] == "I think this v6 row must survive."
    with sqlite3.connect(db_path) as conn:
        assert conn.execute("PRAGMA user_version").fetchone()[0] == 7
        assert conn.execute(
            "SELECT COUNT(*) FROM erasure_cascade_targets"
        ).fetchone()[0] == 0
        work_after = conn.execute(
            "SELECT work_id, cascade FROM l3_outbox WHERE fact_id = ?",
            ("legacy-v6",),
        ).fetchone()
    assert work_after == work_before


def test_issue504_confirmed_supersede_origin_cascades_end_to_end(
    monkeypatch, tmp_path
):
    """The ordinary supersede operation confirms one source and cascade honors it."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("e2e-derived-source", "I think the original claim is useful.")
    independent_source = _seed(
        "e2e-independent-source", "I think this separate claim is useful."
    )
    graph.merge_fact(source)
    graph.merge_fact(independent_source)

    from core.reconcile import supersede

    derived_id = supersede(
        "e2e-derived-source",
        {
            "fact_id": "e2e-derived-child",
            "claim": "I think this reformulation depends on the original claim.",
            "source": "synthetic-reconcile",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        source_dependency_confirmed=True,
    )
    independent_id = supersede(
        "e2e-independent-source",
        {
            "fact_id": "e2e-independent-child",
            "claim": "I think this replacement came from independent evidence.",
            "source": "synthetic-reconcile",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
    )

    assert get_fact_lineage(derived_id)["source_fact_id"] == "e2e-derived-source"
    assert get_fact_lineage(independent_id) is None
    assert _edge_count(graph, derived_id, dst="e2e-derived-source") == 1
    assert _edge_count(graph, independent_id, dst="e2e-independent-source") == 0

    erase_fact("e2e-derived-source", cascade=True)
    assert is_erased(derived_id)
    assert get_fact(derived_id) is None
    assert graph.get_fact(derived_id) is None

    erase_fact("e2e-independent-source", cascade=True)
    assert not is_erased(independent_id)
    assert get_fact(independent_id) is not None
    assert graph.get_fact(independent_id) is not None
    graph.close()


def test_issue504_reconcile_race_and_confirmation_guards(monkeypatch):
    """Sync races and invalid supersede confirmation fail closed."""
    from core import reconcile
    from core.memory import ErasedFactError

    fact = _seed("reconcile-race-fact", "I think this sync races erasure.")
    graph = get_l3_graph()
    graph.merge_fact(fact)
    monkeypatch.setattr(
        reconcile, "l3_secondary_sync_admissible", lambda *_a, **_k: True
    )
    monkeypatch.setattr(
        reconcile,
        "project_fact_to_l3",
        lambda *_a, **_k: (_ for _ in ()).throw(ErasedFactError("raced")),
    )
    assert reconcile._sync_l3("reconcile-race-fact") is None

    with pytest.raises(ValueError, match="source_dependency_confirmed must be bool"):
        reconcile.supersede(
            "missing-old",
            {"fact_id": "invalid-confirmation", "claim": "I think not."},
            enforce_gate=False,
            source_dependency_confirmed="yes",
        )

    monkeypatch.setattr(reconcile, "get_fact", lambda _fid: None)
    with pytest.raises(ValueError, match="changed before validated promotion"):
        reconcile.supersede(
            "missing-old",
            {
                "fact_id": "missing-staged-snapshot",
                "claim": "I think the staged fact vanished.",
                "source": "synthetic",
                "claim_type": "OPINION",
            },
            enforce_gate=False,
        )


def test_issue504_lineage_is_not_admission_and_supersede_requires_confirmation(
    monkeypatch, tmp_path
):
    """Lineage is durable before admission; independent supersedes do not cascade."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("gate-source", "I think this accepted source is available.")
    graph.merge_fact(source)

    import core.ingest as ingest_mod
    monkeypatch.setattr(ingest_mod, "guardian", lambda *_a, **_k: (False, "synthetic deny"))
    rejected = ingest_mod.ingest(
        "I think this dependent remains pending only.",
        fact_id="gate-rejected-child",
        claim_type="OPINION",
        derived_from_fact_id="gate-source",
    )
    assert not rejected["accepted"]
    assert get_fact_lineage("gate-rejected-child")["source_fact_id"] == "gate-source"
    assert "gate-rejected-child" not in pending_l3_writes()
    assert graph.get_fact("gate-rejected-child") is None

    from core.reconcile import supersede
    old_independent = _seed(
        "supersede-old-independent", "I think the earlier claim is retained."
    )
    old_derived = _seed(
        "supersede-old-derived", "I think the source for a reformulation is retained."
    )
    graph.merge_fact(old_independent)
    graph.merge_fact(old_derived)

    independent_id = supersede(
        "supersede-old-independent",
        {
            "fact_id": "supersede-independent-new",
            "claim": "I think this newer claim came from independent evidence.",
            "source": "internal-reconcile",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
    )
    assert independent_id == "supersede-independent-new"
    assert get_fact_lineage(independent_id) is None
    assert _edge_count(graph, independent_id, dst="supersede-old-independent") == 0
    assert any(
        edge["target"] == independent_id
        for edge in graph.get_edges("supersede-old-independent", "SUPERSEDED_BY")
    )

    dependent_id = supersede(
        "supersede-old-derived",
        {
            "fact_id": "supersede-confirmed-dependent",
            "claim": "I think this reformulation depends on the prior source.",
            "source": "internal-reconcile",
            "confidence": 0.8,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        source_dependency_confirmed=True,
    )
    assert get_fact_lineage(dependent_id)["source_fact_id"] == "supersede-old-derived"

    erase_fact("supersede-old-independent", cascade=True)
    assert get_fact(independent_id) is not None
    assert graph.get_fact(independent_id) is not None
    erase_fact("supersede-old-derived", cascade=True)
    assert get_fact(dependent_id) is None
    assert graph.get_fact(dependent_id) is None
    graph.close()


def test_issue504_erasure_cleanup_outbox_survives_interruption_and_reopen(
    monkeypatch, tmp_path
):
    """A committed tombstone retains cleanup work if graph deletion is interrupted."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("cleanup-source", "I think this source will be erased.")
    child = _seed(
        "cleanup-child", "I think this dependent remains for non-cascade erase.",
        source_id="cleanup-source",
    )
    graph.merge_fact(source)
    graph.merge_fact(child)
    graph.add_edge("cleanup-child", "DERIVED_FROM", "cleanup-source", {})

    def fail_erase(_fact_id):
        raise RuntimeError("synthetic interruption after tombstone")

    monkeypatch.setattr(graph, "erase_fact", fail_erase)
    with pytest.raises(RuntimeError, match="after tombstone"):
        erase_fact("cleanup-source", cascade=False)
    assert is_erased("cleanup-source")
    assert "cleanup-source" in pending_l3_writes()
    assert graph.get_fact("cleanup-source") is not None
    graph.close()

    graph = _reopen_test_l3(monkeypatch, tmp_path)
    from core.pipeline import drain_l3_outbox

    drain_l3_outbox(graph)
    assert graph.get_fact("cleanup-source") is None
    assert graph.get_fact("cleanup-child") is not None
    assert _edge_count(graph, "cleanup-child", dst="cleanup-source") == 0
    assert "cleanup-source" not in pending_l3_writes()
    graph.close()


def test_issue504_stale_ack_cannot_clear_new_erasure_work(monkeypatch, tmp_path):
    """A projection worker's old token cannot acknowledge a newer erase task."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    fact = _seed("token-fact", "I think this fact needs a versioned outbox task.")
    graph.merge_fact(fact)
    enqueue_l3_write("token-fact")
    old_entry = next(
        item for item in pending_l3_write_entries()
        if item["fact_id"] == "token-fact"
    )

    _removed, _dependents, _tombstone, erase_work_id, cascade_pending = (
        begin_fact_erasure(
            "token-fact",
            reason="synthetic_test",
            actor="test",
            has_external_material=True,
            cascade=True,
        )
    )
    assert cascade_pending
    assert erase_work_id != old_entry["work_id"]
    assert ack_l3_write("token-fact", old_entry["work_id"]) is False
    current = next(
        item for item in pending_l3_write_entries()
        if item["fact_id"] == "token-fact"
    )
    assert current["work_id"] == erase_work_id
    assert current["cascade"] == 1

    from core.pipeline import drain_l3_outbox
    drain_l3_outbox(graph)
    assert graph.get_fact("token-fact") is None
    assert "token-fact" not in pending_l3_writes()
    graph.close()


def test_issue504_incomplete_cascade_survives_child_failure_and_reopen(
    monkeypatch, tmp_path
):
    """Parent cascade intent remains pending until descendants finish after restart."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    root = _seed("cascade-root", "I think the cascade root is synthetic.")
    child = _seed(
        "cascade-child", "I think this child depends on the root.",
        source_id="cascade-root",
    )
    grandchild = _seed(
        "cascade-grandchild", "I think this grandchild depends on the child.",
        source_id="cascade-child",
    )
    control = _seed("cascade-independent", "I think this is independent.")
    for item in (root, child, grandchild, control):
        graph.merge_fact(item)
    graph.add_edge("cascade-child", "DERIVED_FROM", "cascade-root", {})
    graph.add_edge("cascade-grandchild", "DERIVED_FROM", "cascade-child", {})

    real_erase = graph.erase_fact

    def fail_child_once(fact_id):
        if fact_id == "cascade-child":
            raise RuntimeError("synthetic child interruption")
        return real_erase(fact_id)

    monkeypatch.setattr(graph, "erase_fact", fail_child_once)
    with pytest.raises(RuntimeError, match="child interruption"):
        erase_fact("cascade-root", cascade=True)
    assert is_erased("cascade-root") and is_erased("cascade-child")
    pending = {item["fact_id"]: item for item in pending_l3_write_entries()}
    assert pending["cascade-root"]["cascade"] == 1
    assert pending["cascade-child"]["cascade"] == 1

    monkeypatch.setattr(graph, "erase_fact", real_erase)
    graph.close()
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    from core.pipeline import drain_l3_outbox
    drain_l3_outbox(graph)

    assert all(is_erased(fid) for fid in (
        "cascade-root", "cascade-child", "cascade-grandchild"
    ))
    assert all(graph.get_fact(fid) is None for fid in (
        "cascade-root", "cascade-child", "cascade-grandchild"
    ))
    assert get_fact("cascade-independent") is not None
    assert graph.get_fact("cascade-independent") is not None
    assert pending_l3_write_entries() == []
    graph.close()


def test_issue504_supersede_edge_cannot_be_written_after_cascade_erasure(
    monkeypatch, tmp_path
):
    """A late reconcile edge cannot reappear after its source was cascaded away."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source = _seed("race-supersede-source", "I think this older claim is live.")
    graph.merge_fact(source)
    import core.reconcile as reconcile_mod

    entered = threading.Event()
    resume = threading.Event()
    safe_add = reconcile_mod.add_edge_for_live_facts
    errors = []

    def pause_then_add(*args, **kwargs):
        entered.set()
        assert resume.wait(10)
        return safe_add(*args, **kwargs)

    monkeypatch.setattr(reconcile_mod, "add_edge_for_live_facts", pause_then_add)

    def do_supersede():
        try:
            reconcile_mod.supersede(
                "race-supersede-source",
                {
                    "fact_id": "race-supersede-child",
                    "claim": "I think this is the revised claim.",
                    "source": "synthetic",
                    "claim_type": "OPINION",
                    "source_status": "USER_REPORTED",
                },
                source_dependency_confirmed=True,
            )
        except Exception as exc:  # surfaced below without hiding thread failures
            errors.append(exc)

    worker = threading.Thread(target=do_supersede, daemon=True)
    worker.start()
    assert entered.wait(10)
    erase_fact("race-supersede-source", cascade=True)
    resume.set()
    worker.join(10)
    assert not worker.is_alive()
    assert len(errors) == 1 and isinstance(errors[0], ValueError)
    assert is_erased("race-supersede-source")
    assert is_erased("race-supersede-child")
    assert graph.get_fact("race-supersede-source") is None
    assert graph.get_fact("race-supersede-child") is None
    assert _edge_count(graph, "race-supersede-source", "SUPERSEDED_BY") == 0
    graph.close()


def test_issue504_legacy_derivation_write_is_fenced_against_cascade_snapshot(
    monkeypatch, tmp_path
):
    """A legacy L3-only edge is either captured or rejected after tombstoning."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source_id = "legacy-edge-race-source"
    child_id = "legacy-edge-race-child"
    # Deliberately create L3-only legacy nodes: record_derivation must use its
    # compatibility path rather than binding new L1 lineage.
    graph.merge_fact({"fact_id": source_id, "claim": "synthetic source"})
    graph.merge_fact({"fact_id": child_id, "claim": "synthetic dependent"})

    edge_write_entered = threading.Event()
    resume_edge_write = threading.Event()
    erasure_started = threading.Event()
    erasure_done = threading.Event()
    real_add_edge = graph.add_edge
    erasure_results = []
    errors = []

    def pause_then_add_edge(*args, **kwargs):
        edge_write_entered.set()
        assert resume_edge_write.wait(10)
        return real_add_edge(*args, **kwargs)

    monkeypatch.setattr(graph, "add_edge", pause_then_add_edge)

    def do_record_derivation():
        try:
            from core.erasure import record_derivation

            record_derivation(child_id, source_id)
        except Exception as exc:
            errors.append(exc)

    def do_erasure():
        try:
            erasure_started.set()
            erasure_results.append(erase_fact(source_id, cascade=True))
        except Exception as exc:
            errors.append(exc)
        finally:
            erasure_done.set()

    writer = threading.Thread(target=do_record_derivation, daemon=True)
    writer.start()
    assert edge_write_entered.wait(10)
    eraser = threading.Thread(target=do_erasure, daemon=True)
    eraser.start()
    assert erasure_started.wait(10)
    erasure_was_fenced = not erasure_done.wait(0.1)
    resume_edge_write.set()
    writer.join(10)
    eraser.join(10)

    assert not writer.is_alive()
    assert not eraser.is_alive()
    assert erasure_was_fenced
    assert errors == []
    assert erasure_results[0]["cascaded"][0]["fact_id"] == child_id
    assert is_erased(source_id) and is_erased(child_id)
    assert graph.get_fact(source_id) is None
    assert graph.get_fact(child_id) is None
    graph.close()


def test_issue504_erasure_first_rejects_late_legacy_derivation(
    monkeypatch, tmp_path
):
    """An installed tombstone blocks a legacy edge before graph cleanup finishes."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source_id = "legacy-edge-erasure-first-source"
    child_id = "legacy-edge-erasure-first-child"
    graph.merge_fact({"fact_id": source_id, "claim": "synthetic source"})
    graph.merge_fact({"fact_id": child_id, "claim": "synthetic dependent"})

    graph_cleanup_entered = threading.Event()
    resume_graph_cleanup = threading.Event()
    real_erase = graph.erase_fact
    erasure_results = []
    errors = []

    def pause_source_cleanup(fact_id):
        if fact_id == source_id:
            graph_cleanup_entered.set()
            assert resume_graph_cleanup.wait(10)
        return real_erase(fact_id)

    monkeypatch.setattr(graph, "erase_fact", pause_source_cleanup)

    def do_erasure():
        try:
            erasure_results.append(erase_fact(source_id, cascade=True))
        except Exception as exc:
            errors.append(exc)

    eraser = threading.Thread(target=do_erasure, daemon=True)
    eraser.start()
    try:
        assert graph_cleanup_entered.wait(10)
        assert get_tombstone(source_id) is not None
        assert graph.get_fact(source_id) is not None

        from core.erasure import record_derivation
        from core.memory import ErasedFactError

        with pytest.raises(ErasedFactError, match="erased fact"):
            record_derivation(child_id, source_id)
        assert _edge_count(graph, child_id, dst=source_id) == 0
    finally:
        resume_graph_cleanup.set()
    eraser.join(10)

    assert not eraser.is_alive()
    assert errors == []
    assert erasure_results[0]["cascaded"] == []
    assert is_erased(source_id)
    assert not is_erased(child_id)
    assert graph.get_fact(source_id) is None
    assert graph.get_fact(child_id) is not None
    assert _edge_count(graph, child_id, dst=source_id) == 0
    graph.close()


def test_issue504_curator_projection_write_is_fenced_against_cascade_erasure(
    monkeypatch, tmp_path
):
    """An erasure waits for an in-flight projection, then removes its whole graph."""
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source_id = "curator-projection-race-source"
    child_id = "curator-projection-race-child"
    source = _seed(source_id, "I think this source is validated.")
    graph.merge_fact(source)

    projection_entered = threading.Event()
    resume_projection = threading.Event()
    erasure_started = threading.Event()
    erasure_done = threading.Event()
    real_merge = graph.merge_fact
    supersede_results = []
    erasure_results = []
    errors = []

    def pause_candidate_merge(payload):
        if payload.get("fact_id") == child_id:
            projection_entered.set()
            assert resume_projection.wait(10)
        return real_merge(payload)

    monkeypatch.setattr(graph, "merge_fact", pause_candidate_merge)

    def do_supersede():
        try:
            from core.review import supersede

            supersede_results.append(supersede(
                source_id,
                {
                    "fact_id": child_id,
                    "claim": "I think this is the curator-approved replacement.",
                    "source": "synthetic-curator-action",
                    "confidence": 0.8,
                    "claim_type": "OPINION",
                    "source_status": "USER_REPORTED",
                },
                actor="synthetic-curator",
                reason="exercise projection versus cascade erasure",
                source_dependency_confirmed=True,
            ))
        except Exception as exc:  # surfaced below without hiding worker failures
            errors.append(exc)

    def do_erasure():
        try:
            erasure_started.set()
            erasure_results.append(erase_fact(source_id, cascade=True))
        except Exception as exc:
            errors.append(exc)
        finally:
            erasure_done.set()

    projector = threading.Thread(target=do_supersede, daemon=True)
    projector.start()
    assert projection_entered.wait(10)
    eraser = threading.Thread(target=do_erasure, daemon=True)
    eraser.start()
    assert erasure_started.wait(10)
    erasure_was_fenced = not erasure_done.wait(0.1)
    resume_projection.set()
    projector.join(10)
    eraser.join(10)

    assert not projector.is_alive()
    assert not eraser.is_alive()
    assert erasure_was_fenced
    assert errors == []
    assert supersede_results[0]["projection_status"] == "completed"
    assert is_erased(source_id) and is_erased(child_id)
    assert get_fact(source_id) is None
    assert get_fact(child_id) is None
    assert graph.get_fact(source_id) is None
    assert graph.get_fact(child_id) is None
    assert _edge_count(graph, source_id, "SUPERSEDED_BY", child_id) == 0
    assert _edge_count(graph, child_id, "DERIVED_FROM", source_id) == 0
    graph.close()


def test_issue504_curator_projection_resumes_in_fresh_process(
    monkeypatch, tmp_path
):
    """A failed L3 projection resumes from the durable journal after process restart."""
    import json
    import os
    import subprocess
    import sys
    from pathlib import Path

    from core import memory, review
    from core.review_decision_store import get_review_decision

    graph = _reopen_test_l3(monkeypatch, tmp_path)
    source_id = "restart-curator-source"
    child_id = "restart-curator-child"
    source = _seed(source_id, "I think this source survives the restart test.")
    graph.merge_fact(source)
    new_fact = {
        "fact_id": child_id,
        "claim": "I think this replacement explicitly depends on its source.",
        "source": "synthetic-curator-restart-test",
        "confidence": 0.8,
        "claim_type": "OPINION",
        "source_status": "USER_REPORTED",
    }
    real_merge = graph.merge_fact

    def fail_child_projection(payload):
        if payload.get("fact_id") == child_id:
            raise RuntimeError("synthetic graph interruption")
        return real_merge(payload)

    monkeypatch.setattr(graph, "merge_fact", fail_child_projection)
    staged = review.supersede(
        source_id,
        new_fact,
        actor="synthetic-curator",
        reason="restart projection recovery",
        source_dependency_confirmed=True,
    )
    assert staged["decision_recorded"] is True
    assert staged["projection_status"] == "failed"
    decision_before_restart = get_review_decision(staged["decision_id"])
    assert decision_before_restart["projection_status"] == "failed"
    assert decision_before_restart["payload"]["audit"]["seq"] == staged["audit_seq"]
    assert memory.get_fact_lineage(child_id)["source_fact_id"] == source_id
    graph.close()

    request = {
        "old_fact_id": source_id,
        "new_fact": new_fact,
        "actor": "synthetic-curator",
        "reason": "restart projection recovery",
        "source_dependency_confirmed": True,
    }
    child_code = (
        "import json, sys; "
        "from core.review_projection import drain_review_projections; "
        "from core.review import supersede; "
        "request = json.loads(sys.argv[1]); "
        "drained = drain_review_projections(limit=100); "
        "retried = supersede(**request); "
        "print(json.dumps({'drained': drained, 'retried': retried}, sort_keys=True))"
    )
    env = os.environ.copy()
    env["VELANTRIM_DB"] = str(memory.SQLITE_PATH)
    env["VELANTRIM_L3_BACKEND"] = "sqlite"
    env["VELANTRIM_L3_PATH"] = str(tmp_path / "issue504-l3.sqlite")
    env["VELANTRIM_STORAGE_PROFILE_PATH"] = str(tmp_path / "storage-profile.json")
    completed = subprocess.run(
        [sys.executable, "-c", child_code, json.dumps(request)],
        cwd=Path(__file__).resolve().parents[1],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert completed.returncode == 0, completed.stderr
    recovery = json.loads(completed.stdout)
    assert recovery["drained"]["completed"] == 1
    assert recovery["retried"]["idempotent"] is True
    assert recovery["retried"]["projection_status"] == "completed"

    decision_after_restart = get_review_decision(staged["decision_id"])
    assert decision_after_restart["projection_status"] == "completed"
    assert decision_after_restart["payload"]["audit"]["seq"] == staged["audit_seq"]
    assert memory.get_fact_lineage(child_id)["source_fact_id"] == source_id
    graph = _reopen_test_l3(monkeypatch, tmp_path)
    assert _edge_count(graph, source_id, "SUPERSEDED_BY", child_id) == 1
    assert _edge_count(graph, child_id, "DERIVED_FROM", source_id) == 1
    graph.close()


def test_issue504_outbox_drain_clears_legacy_queue_hints(monkeypatch):
    """A Redis-style wake-up hint without an L1 token is cleared safely."""
    from core import pipeline
    from core.l3_graph import MockL3Graph

    class LegacyQueue:
        def __init__(self):
            self.cleared = []

        def pending(self):
            return ["legacy-ghost-work"]

        def clear(self, fact_id, work_id=None):
            self.cleared.append((fact_id, work_id))

    queue = LegacyQueue()
    monkeypatch.setattr(pipeline, "get_outbox_queue", lambda: queue)

    assert pipeline.drain_l3_outbox(MockL3Graph()) == 0
    assert queue.cleared == [("legacy-ghost-work", None)]


def test_issue504_outbox_drain_retains_tombstone_when_cleanup_raises(monkeypatch):
    """A recovery failure leaves the durable tombstone work item pending."""
    from core import erasure, pipeline
    from core.l3_graph import MockL3Graph
    from core.memory import begin_fact_erasure

    _seed("recovery-failure-root", "I think this recovery item is durable.")
    begin_fact_erasure(
        "recovery-failure-root", reason="test", actor="test", cascade=True
    )

    def fail_recovery(*_args, **_kwargs):
        raise RuntimeError("synthetic recovery outage")

    monkeypatch.setattr(erasure, "erase_fact", fail_recovery)
    assert pipeline.drain_l3_outbox(MockL3Graph()) == 0
    assert "recovery-failure-root" in pending_l3_writes()


@pytest.mark.parametrize("recovery_fails", [False, True])
def test_issue504_outbox_drain_handles_projection_erasure_race(
    monkeypatch, recovery_fails
):
    """A projection interrupted by a tombstone is cleaned or retained for retry."""
    from core import erasure, pipeline
    from core.l3_graph import get_l3_graph
    from core.memory import ErasedFactError

    fact_id = f"projection-erasure-race-{recovery_fails}"
    fact = _seed(fact_id, "I think this projection races with erasure.")
    graph = get_l3_graph()
    graph.merge_fact(fact)
    enqueue_l3_write(fact_id)

    def erase_then_interrupt(fid, _graph, **_kwargs):
        begin_fact_erasure(fid, reason="test", actor="test", cascade=True)
        raise ErasedFactError("erase won projection race")

    monkeypatch.setattr(pipeline, "project_fact_to_l3", erase_then_interrupt)
    if recovery_fails:
        monkeypatch.setattr(
            erasure,
            "erase_fact",
            lambda *_a, **_k: (_ for _ in ()).throw(
                RuntimeError("synthetic recovery outage")
            ),
        )

    assert pipeline.drain_l3_outbox(graph) == 0
    if recovery_fails:
        assert fact_id in pending_l3_writes()
    else:
        assert fact_id not in pending_l3_writes()
        assert graph.get_fact(fact_id) is None


def test_issue504_outbox_drain_clears_erased_error_without_tombstone(monkeypatch):
    """An unfenced projection error clears only the stale version it observed."""
    from core import pipeline
    from core.l3_graph import MockL3Graph
    from core.memory import ErasedFactError

    fact = _seed("unfenced-projection-error", "I think this row remains live.")
    enqueue_l3_write(fact["fact_id"])
    monkeypatch.setattr(pipeline, "get_tombstone", lambda _fid: None)
    monkeypatch.setattr(
        pipeline,
        "project_fact_to_l3",
        lambda *_a, **_k: (_ for _ in ()).throw(ErasedFactError("stale")),
    )

    assert pipeline.drain_l3_outbox(MockL3Graph()) == 0
    assert fact["fact_id"] not in pending_l3_writes()


def test_issue504_outbox_drain_retains_fact_until_lineage_source_is_projected():
    """A live L1 source missing from L3 leaves the child's repair token pending."""
    from core import pipeline
    from core.l3_graph import MockL3Graph

    source = _seed("pending-source-l1-only", "I think source projection is pending.")
    child = _seed(
        "pending-child-l1-only", "I think the child depends on the source.",
        source_id=source["fact_id"],
    )
    enqueue_l3_write(child["fact_id"])

    assert pipeline.drain_l3_outbox(MockL3Graph()) == 0
    assert child["fact_id"] in pending_l3_writes()
