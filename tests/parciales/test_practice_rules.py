from servicio.logic import get_period, get_rule


def test_contrato_reglas():
    assert isinstance(get_rule("signature"), str)
    assert "pendiente" in get_rule("rejected_exam")
    assert get_rule("desconocida") is None


def test_leap_year():
    assert get_period(2024, 2).endswith("2024-02-29")


def test_non_leap_year():
    assert get_period(2023, 2).endswith("2023-02-28")
