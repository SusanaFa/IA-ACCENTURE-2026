import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

import json
from datetime import datetime, timezone

from langchain_core.runnables import RunnableLambda

from src.support_router import (
    build_classification_chain,
    build_support_response_chains,
    build_support_router,
)


def main():
    # Localiza la configuración desde la raíz del proyecto.
    project_root = Path(__file__).resolve().parent.parent
    load_dotenv(dotenv_path=project_root / ".env")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Falta configurar GEMINI_API_KEY en .env.")

    # Contexto de prueba: no describe funcionalidades reales de Examia.
    context = (
        "Escenario ficticio de soporte. "
        "La guía de uso está en la sección Ayuda. "
        "Para investigar un error de carga, se necesita el mensaje "
        "de error y la hora aproximada del intento. "
        "No hay plazos de solución ni cambios de producto confirmados."
    )

    cases = [
        {
            "id": "question_01",
            "message": "¿Dónde encuentro la guía de uso?",
            "expected_category": "question",
        },
        {
            "id": "complaint_01",
            "message": (
                "La carga falla y estoy molesta porque "
                "no puedo continuar trabajando."
            ),
            "expected_category": "complaint",
        },
        {
            "id": "suggestion_01",
            "message": "Propongo agregar una opción de modo oscuro.",
            "expected_category": "suggestion",
        },
        {
            "id": "unknown_01",
            "message": "Necesito ayuda y también quiero proponer una mejora.",
            "expected_category": "unknown",
        },
    ]

    model_name = "gemini-3.1-flash-lite"
    model = ChatGoogleGenerativeAI(
        model=model_name,
        api_key=api_key,
        timeout=30,
        max_retries=2,
    )

    classifier = build_classification_chain(model)
    routes = build_support_response_chains(model)
    classification_record = {}

    def record_classification(data):
        # Conserva la etiqueta que realmente devuelve el clasificador.
        category = classifier.invoke(data)
        classification_record["category"] = category
        return category

    router = build_support_router(
        RunnableLambda(record_classification),
        question_chain=routes["question"],
        complaint_chain=routes["complaint"],
        suggestion_chain=routes["suggestion"],
        fallback_chain=routes["fallback"],
    )

    started_at = datetime.now(timezone.utc)
    evidence_dir = project_root / "docs" / "evidencias"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    evidence_path = evidence_dir / (
        f"support_router_results_"
        f"{started_at.strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    evidence = {
        "started_at_utc": started_at.isoformat(),
        "model": model_name,
        "context": context,
        "status": "running",
        "results": [],
    }

    def save_evidence():
        evidence_path.write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    # Comprueba que se puede guardar antes de consultar la API.
    save_evidence()

    try:
        for case in cases:
            classification_record.clear()
            record = {**case, "status": "running"}
            evidence["results"].append(record)

            try:
                response = router.invoke({
                    "message": case["message"],
                    "context": context,
                })

                record["response"] = str(response)
                record["status"] = "completed"
            except Exception as error:
                record["status"] = "failed"
                record["error_type"] = type(error).__name__
                raise
            finally:
                category = classification_record.get("category")
                record["observed_category"] = category

                # Corresponde a las condiciones del enrutador actual.
                record["selected_route"] = (
                    category
                    if category in {"question", "complaint", "suggestion"}
                    else "fallback" if category is not None else None
                )
                record["classification_matches"] = (
                    category == case["expected_category"]
                    if category is not None else None
                )
                save_evidence()

            print(f"\n{case['id']} → {record['selected_route']}")
            print(f"Clasificación: {category}")
            print(record["response"])

        evidence["status"] = "completed"
    except Exception:
        evidence["status"] = "failed"
        raise
    finally:
        evidence["finished_at_utc"] = datetime.now(
            timezone.utc
        ).isoformat()
        save_evidence()
        print(f"\nEvidencia guardada: {evidence_path}")


if __name__ == "__main__":
    main()