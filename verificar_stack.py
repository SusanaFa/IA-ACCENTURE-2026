"""Prueba final del stack ficticio en un proyecto Compose propio y temporal."""

import argparse
import subprocess
import sys
from pathlib import Path
from uuid import uuid4


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True, help="Ruta nueva de evidencia JSONL")
    args = parser.parse_args()
    if args.output.exists():
        print("La evidencia ya existe; indica una ruta nueva.")
        return 1
    project = f"examia-check-{uuid4().hex[:12]}"
    base = ["docker", "compose", "--env-file", "config/compose.defaults", "-p", project]
    created = False
    try:
        subprocess.run([*base, "config", "--quiet"], check=True)
        # El proyecto único evita detener servicios de otras composiciones.
        created = True
        subprocess.run([*base, "up", "-d", "--wait", "--no-build"], check=True)
        result = subprocess.run([sys.executable, "ejecutar_escenarios.py", "--output", str(args.output)])
        return result.returncode
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("No fue posible levantar o verificar la composición.")
        return 1
    finally:
        if created:
            subprocess.run([*base, "down"], check=False)


if __name__ == "__main__":
    raise SystemExit(main())
