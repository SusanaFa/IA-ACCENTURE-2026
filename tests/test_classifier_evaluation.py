from collections import Counter
import pytest
from src.classifier_evaluation import CASES, evaluate_response, summarize_evidence
from src.dataset_tuning import RAW_EXAMPLES


def test_test_sample_is_separate_balanced_and_fictitious():
    assert len(CASES) == 20
    assert Counter(topic for _, topic in CASES) == {"signature": 5, "monthly_assignment": 5, "rejected_exam": 5, "other": 5}
    assert {q.casefold() for q, _ in CASES}.isdisjoint({q.casefold() for q, _ in RAW_EXAMPLES})
    assert len({q.casefold() for q, _ in CASES}) == 20


def test_format_and_classification_are_measured_separately():
    assert evaluate_response('{"topic":"signature"}', "signature") == {"valid_format": True, "predicted_topic": "signature", "correct_topic": True}
    assert evaluate_response('{"topic":"other"}', "signature")["valid_format"] is True
    assert evaluate_response('{"topic":"other"}', "signature")["correct_topic"] is False
    assert evaluate_response("No sé", "signature")["valid_format"] is False
    assert evaluate_response('{"topic": []}', "signature")["valid_format"] is False


def test_summary_recalculates_format_and_rejects_incomplete_sample():
    records = [{"case": i, "question": question, "expected_topic": expected,
                "model_output": '{"topic":"' + expected + '"}', "valid_format": False}
               for i, (question, expected) in enumerate(CASES, 1)]
    assert summarize_evidence(records) == {"count": 20, "invalid_format": 0,
                                            "correct_topic": 20, "format_problem": False}
    with pytest.raises(ValueError):
        summarize_evidence(records[:19])
