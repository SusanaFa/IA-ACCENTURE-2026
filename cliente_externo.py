"""Ejecuta la tabla de práctica contra un servicio local iniciado aparte."""

import sys
import httpx2
from casos import CASES, execute_case


def run(base_url="http://127.0.0.1:8000"):
    with httpx2.Client(base_url=base_url, timeout=10) as client:
        results = []
        for case in CASES:
            passed, status = execute_case(client, case)
            results.append((case, passed, status))
            print(f"{'PASA' if passed else 'FALLA'} {case['id']}: esperado {case['status']}, recibido {status}")
    return results


if __name__ == "__main__":
    try:
        results = run(sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000")
    except httpx2.RequestError:
        print("No se pudo conectar al servicio local.")
        raise SystemExit(1)
    raise SystemExit(0 if all(passed for _, passed, _ in results) else 1)
