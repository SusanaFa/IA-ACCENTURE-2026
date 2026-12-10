from collections import Counter
from src.text_pipeline import process_text


def count_matches(
    reference_tokens: list[str],
    response_tokens: list[str],
) -> int:
    """Cuenta coincidencias respetando la frecuencia de cada token."""
    reference_counts = Counter(reference_tokens)
    response_counts = Counter(response_tokens)

    # Para cada palabra compartida, conserva la menor cantidad.
    matching_counts = reference_counts & response_counts

    # Suma las cantidades, no el número de palabras diferentes.
    return sum(matching_counts.values())

def calculate_precision_recall_f1(
    reference_tokens: list[str],
    response_tokens: list[str],
) -> dict[str, float]:
    """Calcula coincidencia léxica considerando las repeticiones."""
    # Convención del ejercicio: si algún lado está vacío, devuelve ceros.
    if not reference_tokens or not response_tokens:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}

    matches = count_matches(reference_tokens, response_tokens)

    # Qué proporción de la respuesta coincide con la referencia.
    precision = matches / len(response_tokens)

    # Qué proporción de la referencia está cubierta por la respuesta.
    recall = matches / len(reference_tokens)

    # Evita dividir por cero cuando no hay coincidencias.
    if precision + recall == 0:
        f1 = 0.0
    else:
        f1 = 2 * precision * recall / (precision + recall)

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }

def calculate_metrics(
    reference_text: str,
    response_text: str,
) -> dict[str, float]:
    """Normaliza ambos textos y calcula precisión, recall y F1."""
    reference_tokens = process_text(reference_text)
    response_tokens = process_text(response_text)

    return calculate_precision_recall_f1(
        reference_tokens,
        response_tokens,
    )

def summarize_metrics(
    results: list[dict[str, float]],
) -> dict[str, float]:
    """Promedia las métricas dando el mismo peso a cada caso."""
    if not results:
        return {
            "mean_precision": 0.0,
            "mean_recall": 0.0,
            "mean_f1": 0.0,
        }

    total_cases = len(results)

    return {
        "mean_precision": sum(
            result["precision"] for result in results
        ) / total_cases,
        "mean_recall": sum(
            result["recall"] for result in results
        ) / total_cases,
        "mean_f1": sum(
            result["f1"] for result in results
        ) / total_cases,
    }

