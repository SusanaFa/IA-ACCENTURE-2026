"""Ensayo real con corpus de práctica: crea un índice y registra resultados."""

import argparse
import json
import os
from pathlib import Path
from time import perf_counter

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from src.rag_evaluation import retrieval_metrics
from src.rag_index import create_index, open_index
from src.rag_pipeline import answer_question, estimate_generation_cost
from src.prompt_registry import read_released_prompt


CASES = [
    ("¿Qué exige la firma para cobrar y pagar?", ["02_firma.txt:0"]),
    ("¿Hay que esperar la liberación?", ["02_firma.txt:0"]),
    ("¿Está definida la fecha de imputación mensual?", ["01_periodo.txt:0", "03_pendientes.txt:0"]),
    ("¿Cuándo comienza y termina el período mensual?", ["01_periodo.txt:0"]),
    ("¿Cómo se tratan los exámenes rechazados?", ["03_pendientes.txt:0"]),
    ("¿Puede el agente ejecutar pagos?", ["05_agente.txt:0"]),
    ("¿Para qué se usa la IA en Examia?", ["04_alcance.txt:0"]),
    ("¿La memoria del agente es persistente?", ["05_agente.txt:0"]),
]


def main():
    parser = argparse.ArgumentParser(description="Consulta Gemini con documentos de práctica y puede generar cargos.")
    parser.add_argument("--embedding-model", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--index-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--release-file", required=True, type=Path, help="Selección local de prompt revisada")
    parser.add_argument("--reuse-index", action="store_true", help="Abre el índice existente en lugar de crearlo")
    parser.add_argument("--case", type=int, choices=range(1, len(CASES) + 1), help="Ejecuta un único caso por número")
    parser.add_argument("--input-price-per-million", type=float)
    parser.add_argument("--output-price-per-million", type=float)
    args = parser.parse_args()
    if (args.input_price_per_million is None) != (args.output_price_per_million is None):
        parser.error("Proporciona ambas tarifas de generación o ninguna.")
    if args.input_price_per_million is not None and min(args.input_price_per_million, args.output_price_per_million) < 0:
        parser.error("Las tarifas no pueden ser negativas.")
    if not (os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")):
        parser.error("Configura la credencial en el entorno; este ensayo no lee .env.")
    read_released_prompt(str(args.release_file))
    # El archivo exclusivo conserva resultados parciales si una consulta falla.
    with args.output.open("x", encoding="utf-8") as output:
        embeddings = GoogleGenerativeAIEmbeddings(model=args.embedding_model)
        if not args.reuse_index:
            started = perf_counter()
            create_index(Path("docs/rag_corpus"), args.index_dir, embeddings)
            elapsed = perf_counter() - started
            output.write(json.dumps({"stage": "index", "index_seconds": elapsed,
                                     "embedding_model": args.embedding_model,
                                     "embedding_tokens": None}, ensure_ascii=False) + "\n")
            output.flush()
        index = open_index(args.index_dir, embeddings, corpus_dir=Path("docs/rag_corpus"))
        model = ChatGoogleGenerativeAI(model=args.model)
        cases = [CASES[args.case - 1]] if args.case else CASES
        for question, relevant in cases:
            result = answer_question(index, model, question, release_path=str(args.release_file))
            generation_cost = None
            if args.input_price_per_million is not None:
                generation_cost = estimate_generation_cost(result["usage"], args.input_price_per_million,
                                                           args.output_price_per_million)
            result.update({"stage": "query", "question": question,
                           "metrics": retrieval_metrics(result["chunk_ids"], relevant),
                           "model": args.model,
                           "generation_cost_estimate": generation_cost,
                           "input_price_per_million": args.input_price_per_million,
                           "output_price_per_million": args.output_price_per_million,
                           "total_cost": None,
                           "cost_note": "El costo total es desconocido: no se registran tokens de embeddings."})
            output.write(json.dumps(result, ensure_ascii=False) + "\n")
            output.flush()
    print(f"Ensayo terminado. Revisa resultados y citas en {args.output}")


if __name__ == "__main__":
    main()
