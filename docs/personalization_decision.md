# Decisión de personalización para Examia — bloque 30

## Caso y evidencia

Examia debe explicar reglas de conciliación y señalar las que siguen pendientes; las decisiones y cálculos financieros se reservan a reglas explícitas y revisión humana. La imputación mensual y el tratamiento de rechazados no están definidos. La evidencia RAG del proyecto muestra recuperación de las fuentes esperadas en ocho casos, pero la primera corrida produjo una respuesta incorrecta sobre la relación entre firma y liberación. Corregir la fuente y repetir el ensayo mejoró ese caso; una muestra pequeña no demuestra confiabilidad general. Fuentes: `docs/evidencias/rag_trial_01.jsonl` y `docs/evidencias/rag_trial_02.jsonl`.

El dataset del bloque 29 contiene 16 ejemplos ficticios y equilibrados para clasificar temas. Es una demostración de formato, no un conjunto de entrenamiento validado para producción ni una evaluación independiente.

## Comparación

| Alternativa | Adecuación a Examia | Datos, infraestructura y tiempo |
| --- | --- | --- |
| RAG | Permite aportar fuentes identificables al explicar reglas; no garantiza que el modelo las interprete bien. | Requiere mantener y revisar el corpus, los índices y las citas; hay costos por embeddings y consultas. El costo total del ensayo no se registró. |
| Fine-tuning completo | Podría cambiar el comportamiento de un modelo, pero no sustituye una fuente actualizada ni resuelve reglas no definidas. | Requiere datos representativos, evaluación independiente, recursos y mantenimiento; el costo para Examia no se ha medido. |
| PEFT | Ajusta parte de los parámetros y podría estudiarse para un comportamiento estable de clasificación. | Requiere datos etiquetados suficientes, infraestructura y evaluación; 16 ejemplos de práctica no son evidencia de viabilidad. |
| Soft-prompting | Puede orientar el comportamiento de un modelo compatible mediante parámetros de prompt entrenables. | Requiere acceso e infraestructura adecuados y medición propia; aquí no se ha probado. |

## Decisión y límites

Mantener como punto de partida un prototipo RAG con fuentes revisadas, reglas financieras explícitas y supervisión humana. El prompt y las herramientas pueden estructurar respuestas, pero no reemplazan la validación factual ni autorizan transacciones. No se propone entrenar un modelo con el dataset de práctica. Esta decisión es provisional: no se ha evaluado en producción ni con datos reales.

Reconsiderar un ajuste de comportamiento solo si se dispone de ejemplos autorizados y representativos, un conjunto de evaluación separado y evidencia de que las alternativas de prompt y validación son insuficientes. Antes de adoptarlo, comparar calidad, riesgos, costos y esfuerzo de mantenimiento; conservar fuentes actualizadas mediante RAG cuando la necesidad sea información.

Las preguntas del método del curso sobre frecuencia de cambio, volumen de datos y recursos deben responderse con evidencia específica: aquí no existe un registro suficiente para asignar frecuencias, costos o disponibilidad de infraestructura. No se inventan cifras.
