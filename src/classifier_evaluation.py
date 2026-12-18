"""Muestra ficticia independiente para revisar formato de clasificación."""

import argparse
import json
import os
from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from src.dataset_tuning import TOPICS


CASES = [
    ("¿Una firma es indispensable para facturar el examen al centro?", "signature"),
    ("¿Puedo pagar al informante si el estudio carece de firma?", "signature"),
    ("En un examen firmado, ¿la liberación condiciona el cobro?", "signature"),
    ("Explica qué exige la firma antes del pago médico.", "signature"),
    ("¿Qué requisito de firma afecta al cobro?", "signature"),
    ("¿Qué fecha determina a qué mes se asigna un estudio?", "monthly_assignment"),
    ("Un examen ingresó en marzo y se firmó en abril; ¿qué mes corresponde?", "monthly_assignment"),
    ("¿Se usa la fecha de firma para imputar el examen?", "monthly_assignment"),
    ("¿Cómo decido el período de imputación de un estudio?", "monthly_assignment"),
    ("¿Existe una fecha confirmada para la asignación mensual?", "monthly_assignment"),
    ("¿Qué se hace si un estudio figura como rechazado?", "rejected_exam"),
    ("Necesito conocer el procedimiento ante un rechazo de examen.", "rejected_exam"),
    ("¿La regla de exámenes rechazados ya fue definida?", "rejected_exam"),
    ("¿Cómo se gestiona un resultado marcado como rechazado?", "rejected_exam"),
    ("Revisemos el tratamiento de un estudio rechazado.", "rejected_exam"),
    ("Buenas tardes, ¿cómo funciona Examia?", "other"),
    ("¿Qué día termina el mes de junio?", "other"),
    ("Necesito orientación para ingresar a la aplicación.", "other"),
    ("Cuéntame qué tareas puede apoyar el prototipo.", "other"),
    ("¿Cuál es el propósito general del proyecto?", "other"),
]

INSTRUCTION = (
    "Clasifica el tema principal de la consulta de Examia. "
    "signature: requisito de firma o liberación para cobro/pago; "
    "monthly_assignment: fecha o mes que imputa un examen; "
    "rejected_exam: tratamiento de exámenes rechazados; "
    "other: cualquier otra consulta. Devuelve exclusivamente un objeto JSON "
    'con la única clave "topic" y una de esas cuatro etiquetas. '
    "No respondas la consulta ni inventes reglas."
)


def evaluate_response(text: str, expected: str) -> dict:
    """Separa la validez del formato de la exactitud de la clasificación."""
    try:
        parsed = json.loads(text)
    except (ValueError, TypeError):
        return {"valid_format": False, "predicted_topic": None, "correct_topic": False}
    valid = (isinstance(parsed, dict) and set(parsed) == {"topic"}
             and isinstance(parsed.get("topic"), str) and parsed["topic"] in TOPICS)
    predicted = parsed["topic"] if valid else None
    return {"valid_format": valid, "predicted_topic": predicted, "correct_topic": predicted == expected}


def summarize_evidence(records: list[dict]) -> dict:
    """Recalcula los resultados si la traza contiene los 20 casos esperados."""
    if len(records) != len(CASES):
        raise ValueError("La muestra debe contener los 20 casos")
    assessed = []
    for i, (record, (question, expected)) in enumerate(zip(records, CASES), 1):
        if record.get("case") != i or record.get("question") != question or record.get("expected_topic") != expected:
            raise ValueError(f"El caso {i} no coincide con la muestra")
        assessed.append(evaluate_response(record.get("model_output"), expected))
    invalid = sum(not item["valid_format"] for item in assessed)
    return {"count": len(assessed), "invalid_format": invalid,
            "correct_topic": sum(item["correct_topic"] for item in assessed),
            "format_problem": invalid >= 3}


def main():
    parser = argparse.ArgumentParser(description="Evalúa 20 consultas ficticias con Gemini y puede generar cargos.")
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", type=Path, required=True, help="Archivo JSONL nuevo")
    args = parser.parse_args()
    if not (os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")):
        parser.error("Configura la credencial en el entorno; no se lee .env.")
    model = ChatGoogleGenerativeAI(model=args.model)
    invalid_count = 0
    correct_count = 0
    with args.output.open("x", encoding="utf-8") as output:
        for i, (question, expected) in enumerate(CASES, 1):
            response = model.invoke([SystemMessage(content=INSTRUCTION), HumanMessage(content=question)])
            record = {"case": i, "model": args.model, "question": question, "expected_topic": expected,
                      "model_output": response.text, **evaluate_response(response.text, expected),
                      "usage": response.usage_metadata}
            invalid_count += not record["valid_format"]
            correct_count += record["correct_topic"]
            output.write(json.dumps(record, ensure_ascii=False) + "\n")
            output.flush()
            print(f"Caso {i}/20 registrado")
    print(f"Muestra terminada. Revisa los resultados en {args.output}")
    print(f"Formato inválido: {invalid_count}/20; tema coincidente: {correct_count}/20")


if __name__ == "__main__":
    main()
