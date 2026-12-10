import json
from datetime import datetime
from pathlib import Path

from src.evaluation_cases import CASES
from src.gemini_client import generate_text
from src.text_metrics import calculate_metrics, summarize_metrics


SYSTEM_INSTRUCTION = (
    "Responde en español con una sola frase breve, sin Markdown. "
    "Usa únicamente las reglas y antecedentes de la pregunta. "
    "No inventes reglas, fechas, tarifas ni autorizaciones."
)


def run_trial() -> None:
    project_root = Path(__file__).resolve().parents[1]
    output_path = project_root / "docs" / "evidencias" / "evaluation_results.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Asigna un identificador estable a cada pregunta y referencia.
    cases = [
        {
            "id": f"case_{index:02d}",
            "question": question,
            "reference": reference,
        }
        for index, (question, reference) in enumerate(CASES, start=1)
    ]

    configuration = {
        "model": "gemini-3.1-flash-lite",
        "system_instruction": SYSTEM_INSTRUCTION,
        "cases": cases,
    }

    if output_path.exists():
        # Recupera las respuestas guardadas para evitar repetirlas.
        report = json.loads(output_path.read_text(encoding="utf-8"))

        if report["configuration"] != configuration:
            raise ValueError(
                "La configuración cambió. Conserva la evidencia existente "
                "con otro nombre antes de iniciar un ensayo diferente."
            )
    else:
        report = {
            "started_at": datetime.now().astimezone().isoformat(),
            "configuration": configuration,
            "results": [],
        }

    completed_ids = {result["id"] for result in report["results"]}

    for case in cases:
        if case["id"] in completed_ids:
            print(f"{case['id']}: ya guardado; se omite.")
            continue

        print(f"\nGenerando {case['id']}...")

        try:
            response = generate_text(
                case["question"],
                system_instruction=SYSTEM_INSTRUCTION,
            )
        except (ValueError, RuntimeError) as error:
            print(f"Ensayo detenido: {error}")
            print("Las respuestas anteriores permanecen guardadas.")
            break

        metrics = calculate_metrics(case["reference"], response)

        report["results"].append({
            **case,
            "generated_at": datetime.now().astimezone().isoformat(),
            "response": response,
            **metrics,
        })

        # Actualiza el resumen únicamente con las respuestas obtenidas.
        report["summary"] = summarize_metrics(report["results"])
        report["updated_at"] = datetime.now().astimezone().isoformat()

        output_path.write_text(
            json.dumps(report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print(f"Respuesta: {response}")
        print(
            f"Precisión: {metrics['precision']:.1%} | "
            f"Recall: {metrics['recall']:.1%} | "
            f"F1: {metrics['f1']:.1%}"
        )

    print(f"\nRespuestas guardadas: {len(report['results'])}/{len(cases)}")

    if report["results"]:
        summary = report["summary"]
        print(f"Precisión promedio: {summary['mean_precision']:.1%}")
        print(f"Recall promedio: {summary['mean_recall']:.1%}")
        print(f"F1 promedio: {summary['mean_f1']:.1%}")

    print(f"Evidencia: {output_path}")


if __name__ == "__main__":
    run_trial()