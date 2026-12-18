"""Ejecuta escenarios a través de la interfaz local y conserva los fallos."""

import argparse
import json
from pathlib import Path
import httpx2
from escenarios import SCENARIOS


def run(base_url):
    results = []
    with httpx2.Client(base_url=base_url, timeout=40) as client:
        for scenario in SCENARIOS:
            response = client.post("/queries", json={"question": scenario["question"]})
            try:
                body = response.json()
            except ValueError:
                body = {}
            expected_source = scenario["source"]
            passed = (response.status_code == scenario["status"] and
                      scenario["contains"].casefold() in response.text.casefold() and
                      (expected_source is None or expected_source in body.get("sources", [])) and
                      (response.status_code != 200 or body.get("mode") == "simulated"))
            results.append({"id": scenario["id"], "passed": passed, "expected_status": scenario["status"],
                            "actual_status": response.status_code, "mode": body.get("mode")})
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:18080")
    parser.add_argument("--output", type=Path, required=True, help="Ruta nueva; no reemplaza evidencia")
    args = parser.parse_args()
    try:
        results = run(args.base_url)
    except httpx2.RequestError:
        print("No se pudo conectar con la interfaz; no se generó evidencia.")
        return 1
    with args.output.open("x", encoding="utf-8") as output:
        for result in results:
            output.write(json.dumps(result, ensure_ascii=False) + "\n")
    for result in results:
        print(f"{'PASA' if result['passed'] else 'FALLA'} {result['id']}: {result['actual_status']}")
    print(f"Resultado: {sum(result['passed'] for result in results)}/{len(results)}")
    return 0 if all(result["passed"] for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
