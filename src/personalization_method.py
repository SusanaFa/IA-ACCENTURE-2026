"""Método orientativo del curso para comparar estrategias de personalización."""

from itertools import product


WEIGHTS = {
    "information_changes": {"RAG": 3},
    "format_problem": {"PEFT": 2, "full_tuning": 1},
    "large_quality_dataset": {"full_tuning": 2, "PEFT": 1},
    "limited_budget_or_fast_iteration": {"RAG": 2, "PEFT": 1},
    "multiple_variants": {"PEFT": 2},
}
TECHNIQUES = ("RAG", "full_tuning", "PEFT")


def score_strategies(answers: dict[str, bool]) -> tuple[dict[str, int], list[str]]:
    """Calcula puntajes y conserva empates; no acepta supuestos incompletos."""
    if set(answers) != set(WEIGHTS) or any(type(value) is not bool for value in answers.values()):
        raise ValueError("Se requieren cinco respuestas booleanas explícitas")
    scores = dict.fromkeys(TECHNIQUES, 0)
    for key, weights in WEIGHTS.items():
        if answers[key]:
            for technique, points in weights.items():
                scores[technique] += points
    maximum = max(scores.values())
    return scores, [technique for technique in TECHNIQUES if scores[technique] == maximum]


def possible_outcomes(answers: dict[str, bool | None]) -> list[dict]:
    """Explora incógnitas como escenarios, sin convertirlas en hechos."""
    if set(answers) != set(WEIGHTS) or any(value is not None and type(value) is not bool for value in answers.values()):
        raise ValueError("Usa True, False o None para las cinco respuestas")
    unknown = [key for key, value in answers.items() if value is None]
    outcomes = []
    for values in product((False, True), repeat=len(unknown)):
        scenario = {**answers, **dict(zip(unknown, values))}
        scores, winners = score_strategies(scenario)
        outcomes.append({"answers": scenario, "scores": scores, "winners": winners})
    return outcomes


def sensitivity(answers: dict[str, bool]) -> dict:
    """Muestra los resultados al invertir una respuesta cada vez."""
    score_strategies(answers)
    return {key: score_strategies({**answers, key: not value}) for key, value in answers.items()}


def main():
    import json
    from pathlib import Path
    from src.classifier_evaluation import summarize_evidence
    from src.dataset_tuning import RAW_EXAMPLES

    # El umbral de cantidad no demuestra que las etiquetas sean correctas.
    known_dataset = False if len(RAW_EXAMPLES) < 200 else None
    evidence = Path("docs/evidencias/clasificador_20_01.jsonl")
    format_problem = None
    if evidence.is_file():
        with evidence.open(encoding="utf-8") as file:
            format_problem = summarize_evidence([json.loads(line) for line in file])["format_problem"]
    answers = {"information_changes": False, "format_problem": format_problem,
               "large_quality_dataset": known_dataset, "limited_budget_or_fast_iteration": None,
               "multiple_variants": False}
    outcomes = possible_outcomes(answers)
    print(f"Ejemplos de práctica: {len(RAW_EXAMPLES)}; escenarios compatibles: {len(outcomes)}")
    for technique in TECHNIQUES:
        values = [case["scores"][technique] for case in outcomes]
        print(f"{technique}: entre {min(values)} y {max(values)} puntos")
    print("Las respuestas desconocidas son escenarios, no hechos ni una decisión final.")


if __name__ == "__main__":
    main()
