import json
from datetime import datetime
from pathlib import Path

from src.text_metrics import calculate_metrics, summarize_metrics


def run_trial() -> None:
    project_root = Path(__file__).resolve().parents[1]
    evidence_directory = project_root / "docs" / "evidencias"

    source_path = (
        evidence_directory
        / "pipeline_results_20261126_232536_445987.json"
    )

    # Lee las respuestas reales conservadas del Bloque 15.
    source_report = json.loads(source_path.read_text(encoding="utf-8"))

    results = []

    for case in source_report["results"]:
        if case["status"] != "success":
            continue

        metrics = calculate_metrics(
            case["reference"],
            case["response"],
        )

        # Conserva los textos para poder revisar el significado después.
        results.append({
            "name": case["name"],
            "question": case["question"],
            "reference": case["reference"],
            "response": case["response"],
            **metrics,
        })

        print(f"\nCaso: {case['name']}")
        print(f"Precisión: {metrics['precision']:.1%}")
        print(f"Recall: {metrics['recall']:.1%}")
        print(f"F1: {metrics['f1']:.1%}")

    if not results:
        raise ValueError("La evidencia no contiene respuestas exitosas.")

    summary = summarize_metrics(results)

    print(f"\nCasos evaluados: {len(results)}")
    print(f"Precisión promedio: {summary['mean_precision']:.1%}")
    print(f"Recall promedio: {summary['mean_recall']:.1%}")
    print(f"F1 promedio: {summary['mean_f1']:.1%}")

    # Ordena de menor a mayor F1; no modifica la lista original.
    lowest_f1_cases = sorted(results, key=lambda case: case["f1"])

    print("\nOrden de revisión por menor coincidencia léxica:")
    for case in lowest_f1_cases[:3]:
        print(f"{case['name']}: F1 {case['f1']:.1%}")

    evaluated_at = datetime.now().astimezone()
    report = {
        "evaluated_at": evaluated_at.isoformat(),
        "source_file": source_path.name,
        "source_generated_at": source_report["started_at"],
        "model": source_report["model"],
        "results": results,
        "summary": summary,
    }

    # Guarda una evidencia nueva sin reemplazar las respuestas originales.
    output_path = evidence_directory / (
        f"metrics_results_{evaluated_at:%Y%m%d_%H%M%S_%f}.json"
    )
    output_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"\nEvidencia: {output_path}")


if __name__ == "__main__":
    run_trial()