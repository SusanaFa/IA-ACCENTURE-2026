import pytest

from src.text_metrics import (
    calculate_metrics,
    calculate_precision_recall_f1,
    count_matches,
    summarize_metrics,
)


def test_count_matches_limits_repetitions_to_reference_count():
    """Las apariciones adicionales no crean nuevas coincidencias."""
    reference = ["el", "gato"]
    response = ["el", "gato", "el", "gato"]

    assert count_matches(reference, response) == 2


def test_metrics_penalize_extra_repetitions_in_response():
    """Repetir contenido reduce precisión, pero conserva recall."""
    result = calculate_precision_recall_f1(
        ["el", "gato"],
        ["el", "gato", "el", "gato"],
    )

    assert result == pytest.approx({
        "precision": 0.5,
        "recall": 1.0,
        "f1": 2 / 3,
    })


def test_metrics_detect_missing_content():
    """Una respuesta parcial puede tener precisión alta y recall bajo."""
    result = calculate_precision_recall_f1(
        ["el", "gato", "duerme"],
        ["el", "gato"],
    )

    assert result == pytest.approx({
        "precision": 1.0,
        "recall": 2 / 3,
        "f1": 0.8,
    })


def test_metrics_return_one_for_identical_tokens():
    """Dos listas idénticas alcanzan el máximo en las tres métricas."""
    result = calculate_precision_recall_f1(
        ["el", "gato", "el"],
        ["el", "gato", "el"],
    )

    assert result == {
        "precision": 1.0,
        "recall": 1.0,
        "f1": 1.0,
    }


def test_metrics_return_zero_without_matches():
    """Sin palabras compartidas, las tres métricas son cero."""
    result = calculate_precision_recall_f1(
        ["gato"],
        ["perro"],
    )

    assert result == {
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
    }


@pytest.mark.parametrize(
    ("reference", "response"),
    [
        ([], ["gato"]),
        (["gato"], []),
        ([], []),
    ],
)
def test_metrics_handle_empty_tokens(reference, response):
    """Los casos vacíos siguen la convención del ejercicio."""
    result = calculate_precision_recall_f1(reference, response)

    assert result == {
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
    }

def test_calculate_metrics_normalizes_both_texts():
    """Las diferencias de formato desaparecen antes de medir."""
    result = calculate_metrics(
        "El Cielo, es AZUL!",
        "el cielo es azul",
    )

    assert result == {
        "precision": 1.0,
        "recall": 1.0,
        "f1": 1.0,
    }


def test_calculate_metrics_handles_punctuation_only_reference():
    """Una referencia que queda vacía produce métricas en cero."""
    result = calculate_metrics("¡¡¡...!!!", "Una respuesta")

    assert result == {
        "precision": 0.0,
        "recall": 0.0,
        "f1": 0.0,
    }

def test_summarize_metrics_handles_empty_results():
    """Sin evaluaciones, sigue la convención de devolver ceros."""
    assert summarize_metrics([]) == {
        "mean_precision": 0.0,
        "mean_recall": 0.0,
        "mean_f1": 0.0,
    }


def test_summarize_metrics_averages_each_metric_independently():
    """Cada caso aporta el mismo peso al promedio."""
    results = [
        {"precision": 0.5, "recall": 1.0, "f1": 2 / 3},
        {"precision": 1.0, "recall": 0.5, "f1": 2 / 3},
    ]

    summary = summarize_metrics(results)

    assert summary == pytest.approx({
        "mean_precision": 0.75,
        "mean_recall": 0.75,
        "mean_f1": 2 / 3,
    })