# Evidencia de mitigaciones — bloque 43

Complementa `docs/ai_risk_matrix.md` y no cambia las puntuaciones aceptadas por la usuaria. No se calculan valores residuales sin una evaluación humana y evidencia suficiente. Todos los ejemplos son ficticios y se ejecutan sin claves ni proveedor real.

| ID | Riesgo | Evidencia de desarrollo | Estado y limitación |
| --- | --- | --- | --- |
| R-01 | Instrucción maliciosa en un documento | `tests/test_risk_probes.py`: un patrón explícito detiene el flujo antes del modelo. | Parcial: el filtro es heurístico, puede omitir variantes y producir falsos positivos. |
| R-02 | Cita existente con cifra inventada | `tests/test_grounding_review.py` y `tests/test_risk_probes.py`: una cifra ausente del contexto solicita revisión. | Parcial: coincidencia de cifras no verifica unidades, significado ni afirmaciones sin cifras. |
| R-03 | Exposición en eventos | `tests/test_rag_observability.py` utiliza datos ficticios en varios caminos. | Parcial: no audita registros del servidor, bibliotecas, proveedor, copias ni destinos externos. |
| R-04 | Selección de prompt fabricada | Pruebas de `tests/test_prompt_review.py` para pausa y selección local. | Parcial: el archivo local no autentica a quien lo crea; requiere control adicional para producción. |
| R-05 | Regla pendiente tratada como confirmada | Sondas de reglas y escenarios de práctica. | Parcial: la imputación y los rechazados siguen sin decisión de negocio; una persona debe revisarlos. |
| R-06 | Respuesta incorrecta sobre firma o liberación | Evidencias RAG y salvaguarda limitada del flujo. | Parcial: requiere contrastar la respuesta con la regla y revisión humana. |
| R-07 | Costo o latencia inesperados | `docs/rag_cost_review.md` registra mediciones parciales. | Parcial: el costo de embeddings no se midió y no hay costo total. |

Los resultados de desarrollo y la matriz de pruebas no sustituyen la revisión humana. No se han ejecutado ataques contra servicios reales, examinado credenciales ni verificado todos los vectores de inyección o fuga.
