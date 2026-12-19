from verificar_decisiones import parse_decisions, parse_limits


def test_decisions_extract_distinct_sections():
    rows = parse_decisions("## D-01 — Primera\nContexto A\n## D-02 — Segunda\nContexto B\n")
    assert [row[0] for row in rows] == ["D-01", "D-02"]
    assert "Contexto A" in rows[0][1] and "Contexto B" in rows[1][1]


def test_limits_ignore_rows_with_wrong_number_of_columns():
    text = "| LIM-01 | límite | efecto | decisión | origen | R-01 |\n| LIM-02 | incompleta |\n"
    assert [row[0] for row in parse_limits(text)] == ["LIM-01"]
