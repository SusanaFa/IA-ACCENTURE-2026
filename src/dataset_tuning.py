"""Ejemplos ficticios para practicar clasificación de consultas de Examia."""

from collections import Counter
import json

from google.genai import types


TOPICS = frozenset({"signature", "monthly_assignment", "rejected_exam", "other"})
RAW_EXAMPLES = [
    ("¿Es necesaria la firma para cobrar?", "signature"),
    ("¿Se paga al médico si el examen aún no está firmado?", "signature"),
    ("¿Debemos esperar la liberación para pagar un examen firmado?", "signature"),
    ("Explica el requisito de firma para un examen.", "signature"),
    ("¿Qué fecha define el mes de imputación?", "monthly_assignment"),
    ("El examen ingresó en enero y se firmó en febrero: ¿a qué mes corresponde?", "monthly_assignment"),
    ("¿Está definida la fecha para asignar un examen a un período?", "monthly_assignment"),
    ("Necesito saber cómo imputar el examen al mes correspondiente.", "monthly_assignment"),
    ("¿Cómo se trata un examen rechazado?", "rejected_exam"),
    ("¿Qué regla existe para los rechazos?", "rejected_exam"),
    ("Este estudio fue rechazado; ¿qué procedimiento corresponde?", "rejected_exam"),
    ("Necesito revisar el estado de un examen rechazado.", "rejected_exam"),
    ("Hola, ¿qué puedes hacer?", "other"),
    ("¿Cuál es el primer día de abril?", "other"),
    ("Quiero un resumen general de la herramienta.", "other"),
    ("No entiendo cómo acceder al sistema.", "other"),
]


def build_examples(raw=RAW_EXAMPLES) -> list[types.TuningExample]:
    # El JSON solo clasifica la consulta; no resuelve ni autoriza operaciones.
    return [types.TuningExample(text_input=text, output=json.dumps({"topic": topic}, ensure_ascii=False))
            for text, topic in raw]


def validate_examples(examples: list[types.TuningExample]) -> list[str]:
    issues = []
    seen = set()
    for i, example in enumerate(examples):
        text = example.text_input
        if not isinstance(text, str) or not text.strip():
            issues.append(f"ejemplo {i}: entrada vacía")
        else:
            normalized = text.strip().casefold()
            if normalized in seen:
                issues.append(f"ejemplo {i}: entrada duplicada")
            seen.add(normalized)
        try:
            output = json.loads(example.output or "")
        except (ValueError, TypeError):
            issues.append(f"ejemplo {i}: salida JSON inválida")
            continue
        if (not isinstance(output, dict) or set(output) != {"topic"}
                or not isinstance(output.get("topic"), str) or output["topic"] not in TOPICS):
            issues.append(f"ejemplo {i}: esquema o categoría inválida")
    return issues


def count_topics(examples: list[types.TuningExample]) -> Counter:
    """Cuenta categorías de un conjunto previamente validado."""
    if validate_examples(examples):
        raise ValueError("El conjunto contiene ejemplos inválidos")
    return Counter(json.loads(example.output)["topic"] for example in examples)


def main():
    examples = build_examples()
    issues = validate_examples(examples)
    print(f"Ejemplos: {len(examples)}; problemas: {len(issues)}")
    if issues:
        for issue in issues:
            print(issue)
        raise SystemExit(1)
    for topic, count in sorted(count_topics(examples).items()):
        print(f"{topic}: {count}")


if __name__ == "__main__":
    main()
