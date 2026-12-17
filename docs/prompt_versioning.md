# Versionado y revisión humana del prompt — bloque 32

`src/prompt_registry.py` expone dos versiones reales del mensaje de sistema de RAG: `v1` conserva el texto anterior y `v2` corresponde al texto que `build_rag_prompt` utiliza actualmente. Cada versión tiene una huella SHA-256 del texto UTF-8 para identificar cambios; se registran fecha, commit de origen, motivo y modelo validado cuando se conoce, y el autor queda sin atribuir. `latest_version` muestra la última versión registrada, no una aprobación, y `diff_versions` compara el texto. La huella cubre solo el mensaje de sistema, no la plantilla humana ni el resto del flujo. Estas entradas son constantes de código; el registro no proporciona auditoría inmutable ni impide que se cambien manualmente.

`src/prompt_review.py` crea un grafo local que pausa la revisión con `interrupt` y muestra versión, huella y texto. El proceso solo acepta una decisión booleana explícita al reanudar; cuando se indica una ruta nueva, la aprobación crea allí un archivo con versión y huella. El rechazo no crea ese archivo. Las pruebas cubren aprobación, rechazo y valores inválidos. La memoria del grafo es temporal y se pierde al terminar el proceso.

Para practicar con una persona frente a la terminal:

```bash
python -m src.prompt_review_demo --release-file prompt_selection.json
```

La persona ve el texto y la huella y puede escribir `APROBAR`; cualquier otra respuesta rechaza la revisión. El archivo nuevo resultante permite seleccionar esa versión en una llamada local mediante `answer_question(..., release_path="prompt_selection.json")`; la lectura verifica la huella. No se sobrescribe una selección existente.

`answer_question` y el ensayo RAG exigen la ruta de una selección válida antes de recuperar documentos o consultar al modelo; si se rechaza la revisión no se crea el archivo. La huella detecta discrepancias con el texto de una versión conocida. Las pruebas verifican ausencia de selección, rechazo y huella incorrecta.

**Esto no es una puerta de seguridad para producción:** el archivo puede crearse o modificarse fuera del grafo, la huella no autentica a la persona y no existe auditoría persistente de identidad. `build_rag_prompt` sigue siendo una función de bajo nivel accesible por separado. Antes de controlar un despliegue real se requieren identidad, permisos, protección de la selección y auditoría. No hay despliegue de producción en Examia.
