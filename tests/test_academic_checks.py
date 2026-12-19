"""Pruebas de desarrollo de comprobaciones académicas adaptadas."""

from escenarios import SCENARIOS
from verificar_ejecucion import check_log, check_scenarios, validate_results
from verificar_registro import extract_section


def test_scenarios_reject_duplicate_ids():
    assert check_scenarios(SCENARIOS)[0]
    duplicated = [*SCENARIOS[:-1], {**SCENARIOS[-1], "id": SCENARIOS[0]["id"]}]
    assert not check_scenarios(duplicated)[0]


def test_log_requires_a_measured_improvement():
    log = "| 1 | caso | hipótesis | ajuste | 1 de 2 | 1 de 2 | Conservado |\n| 2 | caso | hipótesis | ajuste | 1 de 2 | 1 de 2 | Conservado |"
    assert not check_log(log)[0]


def test_results_reject_wrong_status_even_if_marked_pass():
    scenarios = [{"id": "E-01", "status": 200}]
    records = [{"id": "E-01", "passed": True, "expected_status": 200, "actual_status": 500}]
    assert not validate_results(records, scenarios)


def test_results_reject_unreported_simulated_mode():
    scenarios = [{"id": "E-01", "status": 200}]
    record = {"id": "E-01", "passed": True, "expected_status": 200, "actual_status": 200, "mode": "real"}
    assert not validate_results([record], scenarios)


def test_missing_manual_section_is_not_completed():
    assert extract_section("# Registro\n\n## Siguiente paso\n\nRevisar.", "Qué no se probó") == ""
