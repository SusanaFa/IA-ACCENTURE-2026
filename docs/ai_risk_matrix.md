# Matriz de riesgos de IA generativa — Examia

Alcance: prototipo de consulta y RAG con corpus de práctica, sin acceso a reportes reales ni ejecución de pagos. La probabilidad y el impacto son estimaciones cualitativas para priorizar revisión, no mediciones estadísticas. Una persona debe revisar las respuestas antes de cualquier decisión financiera.

| Riesgo y consecuencia | Probabilidad / impacto | Control actual y evidencia | Brecha y respuesta |
| --- | --- | --- | --- |
| Respuesta incorrecta sobre firma o liberación que influya en un pago | Media / alta | Corpus corregido y salvaguarda textual limitada; se conservaron dos respuestas erróneas y una corrida posterior en `docs/evidencias/`. | La coincidencia no cubre todas las formulaciones; revisar manualmente y no autorizar operaciones a partir de la respuesta. |
| Regla no definida presentada como confirmada, con imputación o tratamiento incorrecto | Media / alta | Las fuentes identifican como pendientes la imputación mensual y los rechazados; el prompt exige informar falta de datos. | Un prompt no garantiza obediencia; revisar respuestas y mantener decisiones financieras fuera del modelo. |
| Inyección en un fragmento recuperado que altere instrucciones o intente exfiltrar datos | Media / alta | Filtro heurístico previo al prompt; las pruebas verifican que un patrón conocido no llegue al modelo. | Puede fallar con variantes o rechazar texto inocuo; no introducir datos reales, revisar el incidente y ampliar pruebas antes de uso operativo. |
| Fuente ausente o cita incorrecta que dé falsa confianza | Media / alta | El contexto exige una fuente y el prompt solicita citas; se registran fuentes recuperadas. | No se valida automáticamente que cada afirmación esté respaldada por su cita; revisar citas y abstenerse ante información insuficiente. |
| Filtración de datos en trazas, prompts o errores | Media / alta | Los eventos estructurados no registran preguntas, respuestas ni errores completos; corpus ficticio. | El ensayo RAG guarda contenido completo de ejemplos ficticios; no introducir datos reales ni exponer credenciales, revisar archivos antes de compartir. |
| Versión de prompt alterada sin revisión | Media / alta | Registro de dos versiones con huella SHA-256 y grafo que pausa hasta recibir una decisión explícita; una aprobación puede crear una selección local verificable. | La selección es opcional y puede modificarse; el flujo predeterminado no la exige. Implementar identidad, autorización obligatoria y auditoría antes de cualquier despliegue real. |
| Costos o latencia inesperados | Media / media | Registro por consulta de duración y tokens de generación cuando el proveedor los informa. | Falta medir tokens de embeddings y costo total; establecer límites y revisar facturación antes de un uso ampliado. |

## Seguimiento

La persona responsable revisa errores y evidencias, suspende el uso del componente afectado y acuerda una corrección antes de volver a probar. Los controles aquí descritos reflejan el prototipo, no una aprobación de seguridad ni una habilitación operativa. La fecha de imputación y los rechazados continúan pendientes de definición.
