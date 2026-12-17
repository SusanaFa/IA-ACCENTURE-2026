import pytest
from src.risk_matrix import assess_risks, is_boundary, risk_category, risk_score


def test_thresholds_and_invalid_inputs():
    assert [risk_category(n) for n in (3, 4, 8, 9, 14, 15, 25)] == ["low", "medium", "medium", "high", "high", "critical", "critical"]
    assert is_boundary(4, 4) is True
    assert is_boundary(1, 1) is False
    for value in (0, 6, True, "3"):
        with pytest.raises(ValueError):
            risk_score(value, 3)


def test_matrix_has_supervision_for_high_risks():
    risks = assess_risks()
    assert len(risks) >= 5
    assert any(item["category"] in ("high", "critical") for item in risks)
    assert all(item["mitigation"] and item["review"] for item in risks)
