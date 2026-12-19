from verificar_api_md import normalize


def test_documentation_comparison_ignores_timestamp_but_not_response():
    first = "Generado en UTC: 2026-01-01T01:00:00+00:00. Respuesta: 200"
    second = "Generado en UTC: 2026-02-02T02:00:00+00:00. Respuesta: 200"
    changed = "Generado en UTC: 2026-02-02T02:00:00+00:00. Respuesta: 500"
    assert normalize(first) == normalize(second)
    assert normalize(first) != normalize(changed)
