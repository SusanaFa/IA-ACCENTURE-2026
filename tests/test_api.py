"""Casos internos de la API con datos ficticios y sin llamadas externas."""

import pytest
from fastapi.testclient import TestClient
from casos import CASES, execute_case
from servicio.main import app
from servicio import logic


@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])
def test_http_cases(case):
    with TestClient(app, raise_server_exceptions=False) as client:
        passed, actual = execute_case(client, case)
    assert passed, f"{case['id']}: esperado {case['status']}, recibido {actual}"


def test_query_adapts_injected_rag_without_external_calls(monkeypatch):
    monkeypatch.setattr(logic, "answer_practice_query", lambda question: {
        "answer": "Respuesta ficticia [regla.txt]", "sources": ["regla.txt"], "trace_id": "demo", "mode": "simulated"})
    with TestClient(app) as client:
        response = client.post("/queries", json={"question": " ¿Qué regla aplica? "})
    assert response.status_code == 200
    assert response.json()["sources"] == ["regla.txt"]


def test_public_sources_are_unique_without_changing_internal_fragment_evidence():
    result = {"answer": "Respuesta [a.txt]", "sources": ["a.txt", "b.txt", "a.txt"],
              "chunk_ids": ["a.txt:0", "b.txt:0", "a.txt:400"], "trace_id": "demo"}
    output = logic.public_query_result(result, "simulated")
    assert output["sources"] == ["a.txt", "b.txt"]
    assert result["chunk_ids"] == ["a.txt:0", "b.txt:0", "a.txt:400"]


def test_errors_do_not_echo_fictitious_secret(monkeypatch):
    marker = "dato-ficticio-privado"
    def fail(question):
        raise RuntimeError(marker)
    monkeypatch.setattr(logic, "answer_practice_query", fail)
    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.post("/queries", json={"question": marker})
    assert response.status_code == 500
    assert marker not in response.text


def test_openapi_documents_endpoints_and_errors():
    schema = app.openapi()
    assert {"/health", "/rules/{topic}", "/periods/{year}/{month}", "/queries"} <= set(schema["paths"])
    assert {"200", "422", "503"} <= set(schema["paths"]["/queries"]["post"]["responses"])
