from verificar_riesgos import risk_ids


def test_risk_parser_ignores_incidental_mentions():
    text = "Mención R-99.\n| R-01 | riesgo |\n| R-02 | riesgo |\n"
    assert risk_ids(text) == ["R-01", "R-02"]
