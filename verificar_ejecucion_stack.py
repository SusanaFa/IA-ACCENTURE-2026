"""Prepara una composición temporal para el contraste EJE en vivo."""

import subprocess
import sys
from uuid import uuid4


def main():
    project = f"examia-eje-{uuid4().hex[:12]}"
    command = ["docker", "compose", "--env-file", "config/compose.defaults", "-p", project]
    status = 1
    started = False
    try:
        subprocess.run([*command, "config", "--quiet"], check=True)
        # Solo se elimina la composición con nombre aleatorio creada aquí.
        started = True
        subprocess.run([*command, "up", "-d", "--wait", "--no-build"], check=True)
        status = subprocess.run([sys.executable, "verificar_ejecucion.py", "--live"]).returncode
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("No fue posible iniciar la composición de prueba.")
    finally:
        if started:
            try:
                subprocess.run([*command, "down"], check=True)
            except (FileNotFoundError, subprocess.CalledProcessError):
                print(f"No se pudo detener la composición temporal {project}; revisa su estado.")
                status = 1
    return status


if __name__ == "__main__":
    raise SystemExit(main())
