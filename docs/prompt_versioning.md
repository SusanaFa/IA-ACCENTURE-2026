# Versionado y revisión humana del prompt — bloque 32

`src/prompt_registry.py` expone dos versiones reales del mensaje de sistema de RAG: `v1` conserva el texto anterior y `v2` corresponde al texto que `build_rag_prompt` utiliza actualmente. Cada versión tiene una huella SHA-256 del texto UTF-8 para identificar cambios. Estas entradas son constantes de código; el registro no proporciona auditoría inmutable ni impide que se cambien manualmente.

`src/prompt_review.py` crea un grafo local que pausa la revisión con `interrupt` y muestra versión, huella y texto. El proceso solo acepta una decisión booleana explícita al reanudar; cuando se indica una ruta nueva, la aprobación crea allí un archivo con versión y huella. El rechazo no crea ese archivo. Las pruebas cubren aprobación, rechazo y valores inválidos. La memoria del grafo es temporal y se pierde al terminar el proceso.

Para practicar con una persona frente a la terminal:

```bash
python -m src.prompt_review_demo --release-file prompt_selection.json
```

La persona ve el texto y la huella y puede escribir `APROBAR`; cualquier otra respuesta rechaza la revisión. El archivo nuevo resultante permite seleccionar esa versión en una llamada local mediante `answer_question(..., release_path="prompt_selection.json")`; la lectura verifica la huella. No se sobrescribe una selección existente.

**La selección es opcional y no es una puerta de despliegue obligatoria:** el flujo predeterminado sigue usando `v2` si se omite la ruta. El archivo puede modificarse fuera de este mecanismo, la decisión no autentica a la persona y no existe una auditoría persistente de identidad. Antes de controlar un cambio real sería necesario integrar una puerta obligatoria con identidad, permisos y auditoría. No hay despliegue de producción en Examia.
