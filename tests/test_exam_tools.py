import pytest

from src.exam_tools import get_exam_rule


@pytest.mark.parametrize("topic", ["monthly_assignment", "rejected_exam"])
def test_pending_rules_require_review(topic):
    result = get_exam_rule.invoke({"topic": topic})
    assert "pendiente" in result
    assert "revisión humana" in result


def test_signature_rule_includes_release_condition():
    result = get_exam_rule.invoke({"topic": " SIGNATURE "})
    assert "firma" in result
    assert "no es necesario esperar su liberación" in result


def test_unknown_rule_does_not_invent_an_answer():
    result = get_exam_rule.invoke({"topic": "tarifas"})
    assert "Regla desconocida" in result


def test_tool_exposes_topic_to_agent():
    assert get_exam_rule.name == "get_exam_rule"
    assert "topic" in get_exam_rule.args
