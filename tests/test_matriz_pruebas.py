"""Pruebas de desarrollo con aplicación local y modelo simulado."""

from fastapi.testclient import TestClient
from matriz_pruebas import SCENARIOS, evaluate, execute, fingerprint
from servicio.main import app
from verificar_matriz import check_evidence, check_structure


def test_matriz_includes_valid_invalid_and_boundary_cases():
    assert {"valid", "invalid", "boundary"} <= {item["kind"] for item in SCENARIOS}
    assert len({item["id"] for item in SCENARIOS}) == len(SCENARIOS)


def test_fingerprint_changes_with_expected_result():
    changed = [{**case} for case in SCENARIOS]
    changed[0]["status"] = 404
    assert fingerprint(changed) != fingerprint()


def test_evaluator_detects_unexpected_status():
    class Response:
        status_code = 200
        text = "firma"
    assert not evaluate({"status": 422, "contains": "firma"}, Response())


def test_old_fingerprint_is_not_accepted_as_current_evidence():
    report = {"matrix_sha256": "anterior", "mode": "simulated",
              "results": [{"id": case["id"], "passed": True, "actual_status": case["status"]} for case in SCENARIOS]}
    assert not check_evidence(report)


def test_structure_rejects_missing_boundary_scenarios():
    assert not check_structure([case for case in SCENARIOS if case["kind"] != "boundary"])


def test_matrix_against_application_with_simulated_model(monkeypatch, reviewed_prompt):
    monkeypatch.setenv("EXAMIA_MODE", "simulated")
    monkeypatch.setenv("EXAMIA_PROMPT_RELEASE", reviewed_prompt)
    with TestClient(app, raise_server_exceptions=False) as client:
        results = execute(client)
    assert all(result["passed"] for result in results), results
