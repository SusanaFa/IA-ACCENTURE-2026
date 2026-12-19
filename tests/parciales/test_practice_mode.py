import pytest
from servicio.logic import ServiceUnavailable, answer_practice_query


def test_contrato_modo_simulado(monkeypatch, reviewed_prompt):
    monkeypatch.setenv("EXAMIA_MODE", "simulated")
    monkeypatch.setenv("EXAMIA_PROMPT_RELEASE", reviewed_prompt)
    result = answer_practice_query("¿Qué exige la firma?")
    assert result["mode"] == "simulated"
    assert "02_firma.txt" in result["sources"]
    assert "02_firma.txt" in result["answer"]


def test_mode_never_implicitly_falls_back(monkeypatch):
    monkeypatch.setenv("EXAMIA_MODE", "unknown")
    with pytest.raises(ServiceUnavailable):
        answer_practice_query("Pregunta ficticia")


def test_simulated_mode_requires_reviewed_prompt(monkeypatch):
    monkeypatch.setenv("EXAMIA_MODE", "simulated")
    monkeypatch.delenv("EXAMIA_PROMPT_RELEASE", raising=False)
    with pytest.raises(ServiceUnavailable):
        answer_practice_query("Pregunta ficticia")
