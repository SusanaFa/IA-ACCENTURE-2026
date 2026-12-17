# Versionado y revisión humana del prompt — bloque 32

`src/prompt_registry.py` expone dos versiones reales del mensaje de sistema de RAG: `v1` conserva el texto anterior y `v2` corresponde al texto que `build_rag_prompt` utiliza actualmente. Cada versión tiene una huella SHA-256 del texto UTF-8 para identificar cambios. Estas entradas son constantes de código; el registro no proporciona auditoría inmutable ni impide que se cambien manualmente.

`src/prompt_review.py` crea un grafo local que pausa la revisión con `interrupt` y muestra versión, huella y texto. El proceso solo acepta una decisión booleana explícita al reanudar; las pruebas cubren aprobación, rechazo y valores inválidos. La memoria del grafo es temporal y se pierde al terminar el proceso.

Para practicar con una persona frente a la terminal:

```bash
python -m src.prompt_review_demo
```

La persona ve el texto y la huella y puede escribir `APROBAR`; cualquier otra respuesta rechaza la revisión. **Este ejercicio no activa, modifica ni despliega el prompt.** No autentica a la persona, no registra una aprobación persistente y no está conectado a un flujo de despliegue. Antes de usarlo para controlar un cambio real sería necesario integrar una puerta obligatoria con identidad, permisos, persistencia y auditoría, y verificar que una ejecución rechazada no pueda activar la versión. No hay despliegue de producción en Examia.
