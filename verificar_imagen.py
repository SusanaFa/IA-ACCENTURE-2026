"""Verifica una imagen local con un contenedor temporal propio y datos ficticios."""

import argparse
import json
import subprocess
import time
from uuid import uuid4

import httpx2
from casos import CASES, execute_case


def docker(*args):
    return subprocess.run(["docker", *args], capture_output=True, text=True, check=True).stdout.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="Nombre de una imagen local ya construida")
    args = parser.parse_args()
    name = f"examia-check-{uuid4().hex}"
    started = False
    try:
        docker("image", "inspect", args.image)
        print("PASA IMG-1: imagen local encontrada")
        docker("run", "-d", "--rm", "--name", name, "-p", "127.0.0.1::8000", args.image)
        started = True
        host_port = docker("port", name, "8000/tcp").splitlines()[0].rsplit(":", 1)[1]
        base_url = f"http://127.0.0.1:{int(host_port)}"
        for _ in range(60):
            try:
                with httpx2.Client(base_url=base_url, timeout=1) as client:
                    if client.get("/health").status_code == 200:
                        break
            except httpx2.RequestError:
                pass
            time.sleep(1)
        else:
            raise RuntimeError("El servicio no respondió dentro del plazo")
        print("PASA IMG-2: salud HTTP")
        uid = docker("exec", name, "id", "-u")
        if uid == "0":
            raise RuntimeError("El servicio corre como root")
        print("PASA IMG-3: usuario no root")
        # Solo comprueba rutas conocidas; no inspecciona todo el sistema de archivos.
        docker("exec", name, "python", "-c", "from pathlib import Path; assert not Path('/app/.env').exists() and not Path('/app/.git').exists()")
        print("PASA IMG-4: sin .env ni .git en /app")
        with httpx2.Client(base_url=base_url, timeout=10) as client:
            results = [(case["id"], *execute_case(client, case)) for case in CASES]
        failed = [case_id for case_id, passed, _ in results if not passed]
        if failed:
            raise RuntimeError(f"Casos HTTP fallidos: {', '.join(failed)}")
        print(f"PASA IMG-5: {len(results)} casos HTTP")
        for _ in range(40):
            status = json.loads(docker("inspect", name, "--format", "{{json .State.Health.Status}}"))
            if status == "healthy":
                break
            if status == "unhealthy":
                raise RuntimeError("Comprobación de salud fallida")
            time.sleep(1)
        else:
            raise RuntimeError("No se confirmó el estado healthy")
        print("PASA IMG-6: estado healthy")
        return 0
    except (FileNotFoundError, subprocess.CalledProcessError, httpx2.RequestError, RuntimeError, ValueError) as error:
        print(f"FALLA: {type(error).__name__}; revisa Docker y el servicio local")
        return 1
    finally:
        if started:
            # El nombre aleatorio identifica exclusivamente el contenedor creado aquí.
            try:
                docker("stop", name)
            except subprocess.CalledProcessError:
                print("No se pudo detener el contenedor temporal; revisa su estado.")


if __name__ == "__main__":
    raise SystemExit(main())
