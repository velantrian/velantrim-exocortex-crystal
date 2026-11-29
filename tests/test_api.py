"""Tests for the optional FastAPI service layer (core/api.py).

Skipped automatically on a stdlib-only install (no fastapi). CI installs the
dev requirements (fastapi + httpx), so these run there.
"""
import pytest

fastapi = pytest.importorskip("fastapi")
from fastapi.testclient import TestClient  # noqa: E402

from core import api, evidence  # noqa: E402


@pytest.fixture
def client(monkeypatch):
    # A TestClient is definitionally a local-development instance. The service
    # now fails closed when no token is configured, so opt into the explicit
    # local-dev bypass here; tests that exercise real token auth set
    # VELANTRIM_API_TOKEN themselves (which takes precedence over the bypass).
    monkeypatch.setenv("VELANTRIM_API_ALLOW_UNAUTH_LOCAL", "1")
    return TestClient(api.create_app())


# ─── health ───────────────────────────────────────────────────────────────────

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["service"] == "velantrim-crystal"


# ─── ingest → ask ──────────────────────────────────────────────────────────────

def test_ingest_then_ask(client):
    r = client.post("/ingest", json={"text": "Lisbon is the capital of Portugal",
                                     "source": "test", "claim_type": "WORLD_FACT"})
    assert r.status_code == 200
    assert r.json()["accepted"] is True

    # The public /ingest surface defaults to source_status=USER_REPORTED
    # (core/api_ingest_policy.py — EXTERNAL/DERIVED/OBSERVED are privileged and
    # gated behind VELANTRIM_API_PRIVILEGED_INGEST + import_mode + evidence_refs,
    # deliberately not exercised by this smoke test), so the fact above is
    # truth_status=USER_CLAIMED and CanonicalView strict grounding
    # (core/canonical_view.py) correctly excludes it from a confident answer.
    r2 = client.post("/ask", json={"query": "what is the capital of Portugal"})
    assert r2.status_code == 200
    assert r2.json()["answer"] is None
    assert "insufficient grounding" in (r2.json().get("error") or "")

    # A genuinely verified fact (seeded via core.ingest directly, mirroring an
    # externally-sourced import — a distinct claim so it gets its own fact_id
    # rather than hitting the USER_CLAIMED fact's exact-duplicate dedup path,
    # which does not change an existing fact's source_status/truth_status)
    # does ground a confident /ask answer.
    from core.ingest import ingest
    verified = ingest("Portugal's capital city is Lisbon", source_status="EXTERNAL")
    evidence.attach_evidence(
        verified["fact"]["fact_id"], "file://portugal.txt",
        source_text="Portugal source", section="fixture",
    )
    r3 = client.post("/ask", json={"query": "what is the capital of Portugal"})
    assert r3.status_code == 200
    assert r3.json()["answer"] is not None


def test_ingest_blocks_llm_output_world_fact(client):
    """Write-path gate (Track 3B pin): POST /ingest with an LLM_OUTPUT
    WORLD_FACT is a valid request (200) but the gate blocks promotion —
    accepted is False with the gate reason. An LLM output cannot become a
    WORLD_FACT through the HTTP write path."""
    r = client.post("/ingest", json={
        "text": "Krellium absorbs all wavelengths of light at room temperature",
        "source": "test", "claim_type": "WORLD_FACT",
        "source_status": "LLM_OUTPUT", "confidence": 0.9,
    })
    assert r.status_code == 200
    body = r.json()
    assert body["accepted"] is False
    assert "LLM_OUTPUT cannot be WORLD_FACT" in body["reason"]


def test_ingest_rejects_empty_text(client):
    # pydantic min_length=1 → 422 before the pipeline is touched.
    assert client.post("/ingest", json={"text": ""}).status_code == 422


def test_ingest_rejects_privileged_source_status_without_import_mode(client):
    r = client.post("/ingest", json={
        "text": "A privileged world fact from the API",
        "source_status": "EXTERNAL",
        "claim_type": "WORLD_FACT",
    })
    assert r.status_code == 422
    assert "privileged source_status" in r.json()["detail"]


def test_ingest_defaults_api_source_status_to_user_reported(client):
    r = client.post("/ingest", json={
        "text": "Lisbon is the capital of Portugal",
        "source": "test", "claim_type": "WORLD_FACT",
    })
    assert r.status_code == 200
    assert r.json()["fact"]["source_status"] == "USER_REPORTED"


def test_ingest_privileged_import_with_env(client, monkeypatch):
    monkeypatch.setenv("VELANTRIM_API_PRIVILEGED_INGEST", "1")
    r = client.post("/ingest", json={
        "text": "The speed of light in vacuum is constant",
        "source_status": "EXTERNAL",
        "import_mode": True,
        "evidence_refs": ["physics/constants.txt"],
        "claim_type": "WORLD_FACT",
        "confidence": 0.95,
    })
    assert r.status_code == 200
    meta = r.json()["fact"]["metadata"]
    assert meta["admission_path"] == "api_privileged_import"
    assert meta["evidence_refs"] == ["physics/constants.txt"]


def test_ingest_invalid_source_status_is_422(client):
    r = client.post("/ingest", json={"text": "A fact", "source_status": "NONSENSE"})
    assert r.status_code == 422


def test_ingest_invalid_claim_type_from_ingest_is_422(client):
    r = client.post("/ingest", json={"text": "A fact", "claim_type": "NONSENSE"})
    assert r.status_code == 422


def test_ask_blocked_returns_200_with_error(client):
    # A query with no grounding is a valid verifiable outcome, not a 500.
    r = client.post("/ask", json={"query": "zzz nonexistent topic qqq"})
    assert r.status_code == 200
    body = r.json()
    assert body["answer"] is None
    assert "error" in body


# ─── receipt → verify ───────────────────────────────────────────────────────────

def test_receipt_and_verify(client):
    # Seeded via core.ingest directly with source_status="EXTERNAL" so the
    # fact is truth_status=VERIFIED and CanonicalView strict grounding
    # (core/canonical_view.py) treats it as groundable — the public /ingest
    # surface defaults to USER_REPORTED/USER_CLAIMED (core/api_ingest_policy.py),
    # which would otherwise leave /receipt with no answer to attest to. This
    # test is about receipt/verify mechanics, not ingest write-policy.
    from core.ingest import ingest
    verified = ingest("Gold is a chemical element", source_status="EXTERNAL")
    evidence.attach_evidence(
        verified["fact"]["fact_id"], "file://gold.txt",
        source_text="Gold source", section="fixture",
    )
    r = client.get("/receipt", params={"q": "tell me about gold"})
    assert r.status_code == 200
    receipt = r.json()
    assert receipt["digest"]

    v = client.post("/verify-receipt", json={"receipt": receipt})
    assert v.status_code == 200
    assert v.json()["digest_valid"] is True
    assert v.json()["verified"] is True


def test_receipt_verify_http_negative_evidence_verdict(client):
    """HTTP 200 says the request was served, not that its receipt passed."""
    from core import memory, provenance
    from core.ingest import ingest

    fact = ingest(
        "A sourced and attributable test claim", source_status="EXTERNAL"
    )["fact"]
    evidence.attach_evidence(
        fact["fact_id"], "file://source.txt",
        source_text="A sourced and attributable test claim",
    )
    receipt = provenance.build_receipt({
        "query": "test", "answer": fact["claim"], "facts": [fact],
    })
    evidence_id = receipt["citations"][0]["evidence"][0]["evidence_id"]
    with memory._db() as conn:
        conn.execute(
            "UPDATE evidence_spans SET source_uri = ? WHERE evidence_id = ?",
            ("file://altered.txt", evidence_id),
        )

    r = client.post("/verify-receipt", json={
        "receipt": receipt, "strict_provenance": True,
    })
    assert r.status_code == 200
    report = r.json()
    assert report["digest_valid"] is True
    assert report["verified"] is False
    assert report["citations"][0]["status"] == "evidence_modified"
    assert report["summary"] == {"evidence_modified": 1}


def test_receipt_blocked_returns_422(client):
    # No grounding → no answer to attest to → build_receipt raises → 422.
    r = client.get("/receipt", params={"q": "zzz nothing matches qqq"})
    assert r.status_code == 422


# ─── evidence ───────────────────────────────────────────────────────────────────

def test_evidence_endpoint(client):
    res = client.post("/ingest", json={"text": "Helium is a noble gas",
                                       "source": "test", "claim_type": "WORLD_FACT",
                                       "confidence": 0.9})
    fact_id = res.json()["fact"]["fact_id"]
    from core import evidence
    evidence.attach_evidence(fact_id, "chem.txt", source_text="Helium is a noble gas")

    r = client.get(f"/evidence/{fact_id}")
    assert r.status_code == 200
    rows = r.json()
    assert rows and rows[0]["source_uri"] == "chem.txt"


def test_evidence_unknown_fact_is_empty(client):
    r = client.get("/evidence/does-not-exist")
    assert r.status_code == 200
    assert r.json() == []


def test_evidence_endpoint_redacts_restricted_fact(client):
    res = client.post("/ingest", json={"text": "A restricted claim with a source",
                                       "source": "test", "claim_type": "WORLD_FACT",
                                       "confidence": 0.9})
    fact_id = res.json()["fact"]["fact_id"]
    from core import evidence
    from core.compliance import restrict_processing
    evidence.attach_evidence(fact_id, "private/notes.txt")
    restrict_processing(fact_id, reason="dispute")

    r = client.get(f"/evidence/{fact_id}")
    assert r.status_code == 200
    assert r.json() == []


# ─── guarded import ──────────────────────────────────────────────────────────────

def test_create_app_without_fastapi_raises(monkeypatch):
    monkeypatch.setattr(api, "_HAS_FASTAPI", False)
    with pytest.raises(RuntimeError, match="optional extra"):
        api.create_app()


# ─── curator review endpoints (WP2) ────────────────────────────────────────────

def _pending_blocked(text="A blocked api review claim"):
    """An LLM_OUTPUT WORLD_FACT is deterministically gate-blocked → Observed."""
    from core.ingest import ingest
    res = ingest(text, claim_type="WORLD_FACT", source_status="LLM_OUTPUT")
    assert res["accepted"] is False
    return res["fact"]["fact_id"]


def test_review_queue_report_item_decisions_flow(client, monkeypatch):
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    fid = _pending_blocked("The api queue shows this claim")

    queue = client.get("/review/queue", params={"diagnose": "true"}).json()
    assert any(i["fact_id"] == fid and i["diagnosis"]["verdict"] == "blocked"
               for i in queue)
    assert client.get("/review/report").json()["pending"] >= 1

    item = client.get(f"/review/item/{fid}")
    assert item.status_code == 200
    assert item.json()["diagnosis"]["verdict"] == "blocked"
    assert client.get("/review/item/ing:nope").status_code == 404

    ok = client.post("/review/approve",
                     json={"fact_id": fid, "actor": "api-curator",
                           "force": True, "reason": "vetted by hand"})
    assert ok.status_code == 200
    assert ok.json()["approved"] is True and ok.json()["override"] is True

    history = client.get("/review/decisions").json()
    assert history[0]["decision"] == "force_approved"
    assert history[0]["actor"] == "api-curator"


def test_review_force_without_reason_is_422(client, monkeypatch):
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    fid = _pending_blocked("A claim force-approved without a reason")
    r = client.post("/review/approve",
                    json={"fact_id": fid, "actor": "x", "force": True})
    assert r.status_code == 422
    assert "reason" in r.json()["detail"]
    r2 = client.post("/review/approve",
                     json={"fact_id": fid, "force": True, "reason": "   "})
    assert r2.status_code == 422


def test_review_force_without_explicit_actor_is_422(client, monkeypatch):
    """force=true demands an explicit actor — no default identity may sign a
    blocking-diagnosis override; a reason longer than 500 chars is also 422."""
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    fid = _pending_blocked("A claim force-approved by nobody")
    r = client.post("/review/approve",
                    json={"fact_id": fid, "force": True, "reason": "vetted"})
    assert r.status_code == 422
    assert "actor" in r.json()["detail"]
    r2 = client.post("/review/approve",
                     json={"fact_id": fid, "actor": "  ", "force": True,
                           "reason": "vetted"})
    assert r2.status_code == 422
    r3 = client.post("/review/approve",
                     json={"fact_id": fid, "actor": "x", "force": True,
                           "reason": "x" * 501})
    assert r3.status_code == 422  # pydantic max_length on reason
    # The fact never moved.
    from core.memory import get_fact
    assert get_fact(fid)["epistemic_state"] == "Observed"


def test_review_decisions_include_claim_false_is_content_free(client, monkeypatch):
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    claim = "A privacy-sensitive http claim"
    fid = _pending_blocked(claim)
    ok = client.post("/review/approve",
                     json={"fact_id": fid, "actor": "api-curator",
                           "force": True, "reason": "vetted by hand"})
    assert ok.status_code == 200
    full = client.get("/review/decisions").json()
    assert full[0]["claim"] == claim            # default keeps the UI working
    lean = client.get("/review/decisions",
                      params={"include_claim": "false"}).json()
    assert "claim" not in lean[0] and "claim_type" not in lean[0]
    assert claim not in str(lean)


def test_review_reject_endpoint_and_404(client, monkeypatch):
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    fid = _pending_blocked("A claim rejected over http")
    r = client.post("/review/reject",
                    json={"fact_id": fid, "actor": "api", "reason": "noise"})
    assert r.status_code == 200 and r.json()["rejected"] is True
    assert client.post("/review/reject",
                       json={"fact_id": "ing:nope"}).status_code == 404
    assert client.post("/review/approve",
                       json={"fact_id": "ing:nope"}).status_code == 404


def test_authenticated_curator_supersede_endpoint_records_lineage_and_cascades(
    client, monkeypatch
):
    """The public endpoint derives identity from auth and honors only explicit lineage."""
    from core.erasure import erase_fact, is_erased
    from core.l3_graph import get_l3_graph
    from core.memory import get_fact, get_fact_lineage, store_fact

    monkeypatch.setenv("VELANTRIM_API_TOKEN", "curator-secret")
    monkeypatch.setenv("VELANTRIM_CURATOR_ACTOR", "casey-curator")
    monkeypatch.setenv("VELANTRIM_CURATOR_ROLES", "CURATOR")
    monkeypatch.setenv("VELANTRIM_CURATOR_SCOPES", "fact:*")
    headers = {"Authorization": "Bearer curator-secret"}
    graph = get_l3_graph()

    def seed(fact_id, claim):
        fact = {
            "fact_id": fact_id,
            "claim": claim,
            "source": "synthetic-api-fixture",
            "epistemic_state": "Validated",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        }
        store_fact(fact)
        graph.merge_fact(fact)

    seed("http-derived-source", "I think the source fact is useful.")
    seed("http-independent-source", "I think the independent source is useful.")

    confirmed = client.post(
        "/review/supersede",
        headers=headers,
        json={
            "old_fact_id": "http-derived-source",
            "new_fact": {
                "fact_id": "http-derived-child",
                "claim": "I think this reformulation depends on its source.",
                "source": "synthetic-curator-action",
                "claim_type": "OPINION",
                "source_status": "USER_REPORTED",
            },
            "source_dependency_confirmed": True,
            "reason": "curator confirmed dependent reformulation",
        },
    )
    assert confirmed.status_code == 200, confirmed.text
    assert confirmed.json()["actor"] == "casey-curator"
    assert confirmed.json()["source_dependency_confirmed"] is True
    assert get_fact_lineage("http-derived-child")["source_fact_id"] == (
        "http-derived-source"
    )

    independent = client.post(
        "/review/supersede",
        headers=headers,
        json={
            "old_fact_id": "http-independent-source",
            "new_fact": {
                "fact_id": "http-independent-child",
                "claim": "I think this replacement came from independent evidence.",
                "source": "synthetic-curator-action",
                "claim_type": "OPINION",
                "source_status": "USER_REPORTED",
            },
            "source_dependency_confirmed": False,
            "reason": "curator confirmed an independent replacement",
        },
    )
    assert independent.status_code == 200, independent.text
    assert independent.json()["actor"] == "casey-curator"
    assert get_fact_lineage("http-independent-child") is None

    history = client.get("/review/decisions", headers=headers).json()
    assert history[0]["decision"] == "superseded"
    assert history[0]["fact_id"] == "http-independent-child"
    assert history[0]["actor"] == "casey-curator"
    assert history[0]["reason"] == "curator confirmed an independent replacement"
    assert history[0]["source_fact_id"] == "http-independent-source"
    assert history[0]["source_dependency_confirmed"] is False

    erase_fact("http-derived-source", cascade=True)
    assert is_erased("http-derived-child")
    assert get_fact("http-derived-child") is None
    erase_fact("http-independent-source", cascade=True)
    assert not is_erased("http-independent-child")
    assert get_fact("http-independent-child") is not None


def test_authenticated_curator_supersede_resumes_durable_projection(
    client, monkeypatch, tmp_path
):
    """A committed curator replacement replays L3 projection without duplicate audit."""
    from core import audit
    from core.l3_graph import get_l3_graph, reset_l3_graph
    from core.memory import get_fact, get_fact_lineage, store_fact
    from core.review import drain_projections

    monkeypatch.setenv("VELANTRIM_API_TOKEN", "curator-secret")
    monkeypatch.setenv("VELANTRIM_CURATOR_ACTOR", "casey-curator")
    monkeypatch.setenv("VELANTRIM_CURATOR_ROLES", "CURATOR")
    monkeypatch.setenv("VELANTRIM_CURATOR_SCOPES", "fact:*")
    monkeypatch.setenv("VELANTRIM_L3_BACKEND", "sqlite")
    monkeypatch.setenv("VELANTRIM_L3_PATH", str(tmp_path / "review-restart.sqlite"))
    reset_l3_graph()
    headers = {"Authorization": "Bearer curator-secret"}
    graph = get_l3_graph()
    source = {
        "fact_id": "resume-supersede-source",
        "claim": "I think this source is synthetic.",
        "source": "synthetic-api-fixture",
        "epistemic_state": "Validated",
        "claim_type": "OPINION",
        "source_status": "USER_REPORTED",
    }
    store_fact(source)
    graph.merge_fact(source)
    payload = {
        "old_fact_id": source["fact_id"],
        "new_fact": {
            "fact_id": "resume-supersede-child",
            "claim": "I think this reformulation depends on the source.",
            "source": "synthetic-curator-action",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        "source_dependency_confirmed": True,
        "reason": "curator confirmed a dependent replacement",
    }
    real_add_edge = graph.add_edge
    interrupted = {"value": False}

    def commit_edge_then_interrupt(src, rel_type, dst, props=None):
        real_add_edge(src, rel_type, dst, props)
        if rel_type == "SUPERSEDED_BY" and not interrupted["value"]:
            interrupted["value"] = True
            raise RuntimeError("synthetic interruption after edge commit")

    monkeypatch.setattr(graph, "add_edge", commit_edge_then_interrupt)
    first = client.post("/review/supersede", headers=headers, json=payload)
    assert first.status_code == 200, first.text
    first_result = first.json()
    assert first_result["superseded"] is True
    assert first_result["projection_status"] == "failed"
    assert get_fact("resume-supersede-source")["epistemic_state"] == "Deprecated"
    assert get_fact("resume-supersede-child")["epistemic_state"] == "Validated"
    assert get_fact_lineage("resume-supersede-child")["source_fact_id"] == (
        "resume-supersede-source"
    )

    # Simulate a process restart after the graph committed one edge but before
    # the projection command was acknowledged in the SQLite review journal.
    reset_l3_graph()
    graph = get_l3_graph()
    drained = drain_projections()
    assert drained["completed"] == 1
    retry = client.post("/review/supersede", headers=headers, json=payload)
    assert retry.status_code == 200, retry.text
    retry_result = retry.json()
    assert retry_result["decision_id"] == first_result["decision_id"]
    assert retry_result["audit_seq"] == first_result["audit_seq"]
    assert retry_result["projection_status"] == "completed"
    assert retry_result["idempotent"] is True
    assert sum(
        item["event"] == "curator_supersede"
        for item in audit.audit_log()
    ) == 1
    assert len(graph.get_edges(
        "resume-supersede-source", "SUPERSEDED_BY"
    )) == 1
    assert len(graph.get_edges(
        "resume-supersede-child", "DERIVED_FROM"
    )) == 1


def test_authenticated_curator_supersede_endpoint_rejects_missing_auth_and_capability(
    client, monkeypatch
):
    from core.memory import get_fact, store_fact

    source = {
        "fact_id": "http-denied-source",
        "claim": "I think this protected source remains unchanged.",
        "source": "synthetic-api-fixture",
        "epistemic_state": "Validated",
        "claim_type": "OPINION",
        "source_status": "USER_REPORTED",
    }
    store_fact(source)
    payload = {
        "old_fact_id": source["fact_id"],
        "new_fact": {
            "fact_id": "http-denied-child",
            "claim": "I think an unauthorized replacement is forbidden.",
            "source": "synthetic-curator-action",
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        },
        "source_dependency_confirmed": True,
        "reason": "unauthorized attempt",
    }
    monkeypatch.setenv("VELANTRIM_API_TOKEN", "curator-secret")
    monkeypatch.setenv("VELANTRIM_CURATOR_ACTOR", "reviewer")
    monkeypatch.setenv("VELANTRIM_CURATOR_ROLES", "REVIEWER")
    monkeypatch.setenv("VELANTRIM_CURATOR_SCOPES", "fact:*")
    assert client.post("/review/supersede", json=payload).status_code == 401
    denied = client.post(
        "/review/supersede",
        headers={"Authorization": "Bearer curator-secret"},
        json=payload,
    )
    assert denied.status_code == 403
    assert denied.json()["detail"] == "principal lacks required capability"
    assert get_fact("http-denied-child") is None


def test_authenticated_curator_supersede_endpoint_error_responses(client, monkeypatch):
    from core.compliance import restrict_processing
    from core.memory import store_fact

    monkeypatch.setenv("VELANTRIM_API_TOKEN", "curator-secret")
    monkeypatch.setenv("VELANTRIM_CURATOR_ACTOR", "casey-curator")
    monkeypatch.setenv("VELANTRIM_CURATOR_ROLES", "CURATOR")
    monkeypatch.setenv("VELANTRIM_CURATOR_SCOPES", "fact:*")
    headers = {"Authorization": "Bearer curator-secret"}

    def seed(fact_id, state="Validated"):
        store_fact({
            "fact_id": fact_id,
            "claim": f"I think {fact_id} is synthetic.",
            "source": "synthetic-api-fixture",
            "epistemic_state": state,
            "claim_type": "OPINION",
            "source_status": "USER_REPORTED",
        })

    def payload(old_id, new_id):
        return {
            "old_fact_id": old_id,
            "new_fact": {
                "fact_id": new_id,
                "claim": f"I think {new_id} is synthetic.",
                "source": "synthetic-curator-action",
                "claim_type": "OPINION",
                "source_status": "USER_REPORTED",
            },
            "source_dependency_confirmed": False,
            "reason": "replacement is independently supported",
        }

    invalid = payload("missing-source", "missing-child")
    invalid["new_fact"] = {}
    assert client.post(
        "/review/supersede", headers=headers, json=invalid
    ).status_code == 422

    missing = client.post(
        "/review/supersede", headers=headers,
        json=payload("no-such-source", "missing-source-child"),
    )
    assert missing.status_code == 404

    seed("observed-supersede-source", state="Observed")
    non_validated = client.post(
        "/review/supersede", headers=headers,
        json=payload("observed-supersede-source", "observed-supersede-child"),
    )
    assert non_validated.status_code == 409
    assert non_validated.json()["detail"].startswith("source is not Validated")

    seed("restricted-supersede-source")
    restrict_processing(
        "restricted-supersede-source", reason="synthetic restriction", actor="test"
    )
    restricted = client.post(
        "/review/supersede", headers=headers,
        json=payload("restricted-supersede-source", "restricted-supersede-child"),
    )
    assert restricted.status_code == 409
    assert restricted.json()["detail"] == "RESTRICTED_BY_POLICY"

    seed("existing-supersede-source")
    seed("existing-supersede-child")
    existing = client.post(
        "/review/supersede", headers=headers,
        json=payload("existing-supersede-source", "existing-supersede-child"),
    )
    assert existing.status_code == 409
    assert existing.json()["detail"] == "replacement fact already exists"


def test_api_token_guard_on_memory_and_review_endpoints(client, monkeypatch):
    """With VELANTRIM_API_TOKEN set, memory and review endpoints require Bearer."""
    monkeypatch.setenv("VELANTRIM_API_TOKEN", "s3cret")
    auth = {"Authorization": "Bearer s3cret"}
    for path in ("/review/queue", "/review/report", "/review/decisions"):
        assert client.get(path).status_code == 401
        assert client.get(
            path, headers={"Authorization": "Bearer wrong"}).status_code == 401
        assert client.get(path, headers=auth).status_code == 200
    assert client.get("/review/item/ing:x").status_code == 401
    assert client.post("/review/approve",
                       json={"fact_id": "ing:x"}).status_code == 401
    assert client.post("/review/reject",
                       json={"fact_id": "ing:x"}).status_code == 401
    # Memory endpoints are guarded too when the token is set.
    assert client.post("/ingest", json={"text": "hello"}).status_code == 401
    assert client.post("/ask", json={"query": "hello"}).status_code == 401
    assert client.get("/receipt", params={"q": "hello"}).status_code == 401
    assert client.post("/verify-receipt",
                       json={"receipt": {"digest": "x"}}).status_code == 401
    assert client.get("/evidence/ing:x").status_code == 401
    assert client.post("/ingest", json={"text": "hello"}, headers=auth).status_code == 200
    # Health and the static review shell stay public.
    assert client.get("/health").status_code == 200
    assert client.get("/review/ui").status_code == 200


def test_api_fails_closed_without_token_or_bypass(monkeypatch):
    """No token AND no local-dev bypass → guarded endpoints refuse with 401.
    The unconfigured service is not implicitly open."""
    monkeypatch.delenv("VELANTRIM_API_TOKEN", raising=False)
    monkeypatch.delenv("VELANTRIM_API_ALLOW_UNAUTH_LOCAL", raising=False)
    c = TestClient(api.create_app())
    assert c.post("/ingest", json={"text": "hello"}).status_code == 401
    assert c.post("/ask", json={"query": "hello"}).status_code == 401
    assert c.get("/review/queue").status_code == 401
    # Public surfaces stay reachable even when unconfigured.
    assert c.get("/health").status_code == 200
    assert c.get("/review/ui").status_code == 200


def test_api_correct_token_accepted(monkeypatch):
    monkeypatch.setenv("VELANTRIM_API_TOKEN", "s3cret")
    monkeypatch.delenv("VELANTRIM_API_ALLOW_UNAUTH_LOCAL", raising=False)
    c = TestClient(api.create_app())
    r = c.post("/ingest", json={"text": "hello"},
               headers={"Authorization": "Bearer s3cret"})
    assert r.status_code == 200


def test_api_wrong_token_rejected(monkeypatch):
    monkeypatch.setenv("VELANTRIM_API_TOKEN", "s3cret")
    c = TestClient(api.create_app())
    # Wrong token, and no token at all, are both rejected.
    assert c.post("/ingest", json={"text": "hello"},
                  headers={"Authorization": "Bearer wrong"}).status_code == 401
    assert c.post("/ingest", json={"text": "hello"}).status_code == 401


def test_api_unauth_local_bypass_accepted(monkeypatch):
    """With no token but VELANTRIM_API_ALLOW_UNAUTH_LOCAL=1, guarded endpoints
    are reachable without a bearer (explicit local-dev opt-in)."""
    monkeypatch.delenv("VELANTRIM_API_TOKEN", raising=False)
    monkeypatch.setenv("VELANTRIM_API_ALLOW_UNAUTH_LOCAL", "1")
    c = TestClient(api.create_app())
    assert c.post("/ingest", json={"text": "hello"}).status_code == 200


def test_ingest_rejects_oversized_text(client):
    assert client.post("/ingest", json={"text": "x" * 10_001}).status_code == 422


def test_ask_rejects_oversized_query(client):
    assert client.post("/ask", json={"query": "x" * 10_001}).status_code == 422


def test_review_ui_is_a_dataless_static_shell(client, monkeypatch):
    """The public /review/ui shell must embed NO claims, fact ids or local
    memory content — data flows only through the guarded JSON endpoints."""
    monkeypatch.setenv("VELANTRIM_DEMO_SEED", "0")
    marker = "an extremely unique zanzibar gateway claim"
    fid = _pending_blocked(marker)
    r = client.get("/review/ui")
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/html")
    html = r.text
    assert "Crystal Review Queue" in html
    assert marker not in html and "zanzibar" not in html
    assert fid not in html
    # And it stays public even when the JSON endpoints are token-guarded.
    monkeypatch.setenv("VELANTRIM_API_TOKEN", "s3cret")
    assert client.get("/review/ui").status_code == 200


def test_review_ui_ships_as_package_data():
    from importlib import resources
    html = resources.files("core").joinpath(
        "_webui/review.html").read_text(encoding="utf-8")
    assert "Crystal Review Queue" in html


def test_review_ui_decision_card_distinguishes_restricted_from_erased():
    """No JS execution harness ships with this repo, so this is a targeted
    text-level check (mirroring test_review_ui_ships_as_package_data above):
    decisionCard() must check `restricted` before falling back to the erased
    "(fact erased)" placeholder, so a restricted decision never renders as
    if the fact had been erased (Codex P2 follow-up on #246)."""
    from importlib import resources
    html = resources.files("core").joinpath(
        "_webui/review.html").read_text(encoding="utf-8")
    assert "function decisionCard" in html
    body = html[html.index("function decisionCard"):html.index("function fill")]
    assert "(fact restricted)" in body
    assert "(fact erased)" in body
    assert "d.restricted" in body
    # The restricted check must be evaluated before the erased/null fallback.
    assert body.index("d.restricted") < body.index('"(fact erased)"')
