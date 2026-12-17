import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_google_genai import ChatGoogleGenerativeAI
import json
from datetime import datetime, timezone

from src.review_chain import build_review_chain


def main():
    # Localiza el proyecto a partir de este archivo.
    project_root = Path(__file__).resolve().parent.parent

    # Carga la configuración sin depender de la carpeta de ejecución.
    load_dotenv(dotenv_path=project_root / ".env")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Falta configurar GEMINI_API_KEY en .env.")

    # Lee el documento que analizará la cadena.
    review_path = project_root / "docs" / "manual_review.md"
    review_text = review_path.read_text(encoding="utf-8")

    if not review_text.strip():
        raise ValueError("El documento de revisión está vacío.")

    print(f"Documento cargado: {review_path.name}")
    print(f"Caracteres: {len(review_text)}")
    print("Clave API disponible.")

    model = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        api_key=api_key,
        timeout=30,
        max_retries=2,
    )

    # Conserva las respuestas intermedias para poder revisarlas.
    stage_outputs = []
    output_parser = StrOutputParser()

    def record_model_response(prompt):
        response = model.invoke(prompt)
        response_text = str(output_parser.invoke(response))
        stage_outputs.append(response_text)
        return response

    # Envuelve el modelo para registrar cada respuesta.
    recorded_model = RunnableLambda(record_model_response)
    chain = build_review_chain(recorded_model)

    print("Cadena de tres etapas preparada.")
        # Prepara una ruta distinta para cada ejecución.
    started_at = datetime.now(timezone.utc)
    evidence_dir = project_root / "docs" / "evidencias"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    evidence_path = evidence_dir / (
        f"review_chain_results_"
        f"{started_at.strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    evidence = {
        "started_at_utc": started_at.isoformat(),
        "model": "gemini-3.1-flash-lite",
        "input_file": "docs/manual_review.md",
        "input_text": review_text,
        "stage_outputs": stage_outputs,
        "status": "running",
    }

    try:
        print("Consultando Gemini en tres etapas...")
        result = chain.invoke({"review_text": review_text})

        evidence["final_output"] = result
        evidence["status"] = "completed"

        print("\nResumen final:\n")
        print(result)
    except Exception as error:
        # Registra el tipo de error y conserva las etapas completadas.
        evidence["status"] = "failed"
        evidence["error_type"] = type(error).__name__
        raise
    finally:
        # Guarda la evidencia tanto si termina como si falla.
        evidence["finished_at_utc"] = datetime.now(
            timezone.utc
        ).isoformat()

        evidence_path.write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print(f"\nEvidencia guardada: {evidence_path}")

if __name__ == "__main__":
    main()