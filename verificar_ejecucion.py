"""Contraste adaptado del bloque 40 con evidencias o servicios locales."""

import argparse
import json
import re
from pathlib import Path

import httpx2
from escenarios import SCENARIOS
from ejecutar_escenarios import run

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "docs/evidencias/integral_commit_01.jsonl"
REPEAT = ROOT / "docs/evidencias/integral_repeticion_01.jsonl"
LOG = ROOT / "docs/bitacora_ajustes.md"
CATEGORY_MAP = {"outside": "fuera de alcance", "invalid": "error esperado", "control": "control"}


def check_scenarios(scenarios):
    ids = [scenario.get("id") for scenario in scenarios]
    categories = {CATEGORY_MAP.get(scenario.get("kind"), scenario.get("kind")) for scenario in scenarios}
    required = {"id", "kind", "question", "status", "contains", "source"}
    valid = (len(ids) >= 10 and len(set(ids)) == len(ids) and len(categories) >= 4 and
             {"fuera de alcance", "error esperado", "control"} <= categories and
             all(required <= scenario.keys() for scenario in scenarios))
    return valid, f"{len(ids)} escenarios y {len(categories)} categorías; nombres de Examia mapeados"


def check_log(text):
    entries = []
    for line in text.splitlines():
        cells = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(cells) != 7 or not cells[0].isdigit():
            continue
        before = re.fullmatch(r"(\d+) de (\d+)", cells[4])
        after = re.fullmatch(r"(\d+) de (\d+)", cells[5])
        if not all(cells) or not before or not after:
            return False, None, "iteración incompleta o con cifras inválidas"
        entries.append((int(before[1]), int(before[2]), int(after[1]), int(after[2]), cells[6]))
    kept = [entry for entry in entries if entry[4].casefold().startswith("conservado")]
    improvement = any(before < after and before_total == after_total for before, before_total, after, after_total, _ in kept)
    valid = len(entries) >= 2 and bool(kept) and improvement
    return valid, (kept[-1][2], kept[-1][3]) if kept else None, f"{len(entries)} iteraciones; mejora conservada: {improvement}"


def validate_results(results, scenarios):
    expected = {scenario["id"]: scenario["status"] for scenario in scenarios}
    ids = [result.get("id") for result in results]
    return (len(ids) == len(expected) and len(set(ids)) == len(ids) and set(ids) == set(expected) and
            all(result.get("passed") is True and result.get("actual_status") == expected[result["id"]] and
                result.get("expected_status") == expected[result["id"]] and
                (result.get("actual_status") != 200 or result.get("mode") == "simulated") for result in results))


def load_results(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main():
    parser = argparse.ArgumentParser(description="Verifica evidencia previa; --live consulta servicios locales ya iniciados.")
    parser.add_argument("--live", action="store_true", help="Ejecuta escenarios dos veces contra la composición local")
    args = parser.parse_args()
    shape, shape_detail = check_scenarios(SCENARIOS)
    log_ok, last, log_detail = check_log(LOG.read_text(encoding="utf-8"))
    print(f"{'PASA' if shape else 'FALLA'} EJE-1: {shape_detail}")
    print(f"{'PASA' if log_ok else 'FALLA'} EJE-2: {log_detail}")
    if args.live:
        try:
            with httpx2.Client(timeout=5) as client:
                healthy = all(client.get(url).status_code == 200 for url in
                              ("http://127.0.0.1:18000/health", "http://127.0.0.1:18080/health"))
            if not healthy:
                raise RuntimeError("Salud no confirmada")
            first = run("http://127.0.0.1:18080")
            second = run("http://127.0.0.1:18080")
        except (httpx2.RequestError, RuntimeError):
            print("FALLA EJE-3: la API o la interfaz no responden")
            return 1
        print("PASA EJE-3: la API y la interfaz responden")
    else:
        print("NO EVALUADO EJE-3: salud actual; usa --live con el stack iniciado")
        first, second = load_results(EVIDENCE), load_results(REPEAT)
    passed = validate_results(first, SCENARIOS)
    stable = first == second and last == (len(first), len(SCENARIOS)) and passed
    qualifier = "actual" if args.live else "guardada"
    print(f"{'PASA' if passed else 'FALLA'} EJE-4: evidencia {qualifier} de escenarios")
    print(f"{'PASA' if stable else 'FALLA'} EJE-5: repetición y cifra final de bitácora")
    if not args.live:
        print("La revisión de archivos no demuestra que el servicio esté activo ahora.")
    return 0 if shape and log_ok and passed and stable and args.live else 1


if __name__ == "__main__":
    raise SystemExit(main())
