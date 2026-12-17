import pytest
from src.personalization_method import possible_outcomes, score_strategies, sensitivity


def test_course_method_preserves_tie_and_sensitivity():
    answers = {"information_changes": False, "format_problem": True,
               "large_quality_dataset": True, "limited_budget_or_fast_iteration": False,
               "multiple_variants": False}
    scores, winners = score_strategies(answers)
    assert scores == {"RAG": 0, "full_tuning": 3, "PEFT": 3}
    assert winners == ["full_tuning", "PEFT"]
    assert sensitivity(answers)["large_quality_dataset"][1] == ["PEFT"]


def test_unknown_is_not_silently_treated_as_false():
    answers = {"information_changes": None, "format_problem": None,
               "large_quality_dataset": False, "limited_budget_or_fast_iteration": None,
               "multiple_variants": None}
    outcomes = possible_outcomes(answers)
    assert len(outcomes) == 16
    assert {winner for case in outcomes for winner in case["winners"]} == {"RAG", "full_tuning", "PEFT"}
    with pytest.raises(ValueError):
        score_strategies(answers)
