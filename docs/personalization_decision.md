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

## Método de cinco preguntas y sensibilidad

El método del curso está implementado en `src/personalization_method.py`: suma puntos a RAG, fine-tuning completo y PEFT, conserva empates y calcula el efecto de invertir cada respuesta. Las respuestas son:

| Criterio del curso | Respuesta | Evidencia disponible |
| --- | --- | --- |
| La información cambia al menos una vez al mes | Desconocida | No hay seguimiento de cambios de fuentes durante tres meses. |
| Al menos 3 de 20 respuestas incumplen formato o tono | Desconocida | No se ha evaluado esa muestra para el clasificador del bloque 29. |
| Al menos 200 ejemplos etiquetados y revisión de calidad | No | Existen 16 ejemplos ficticios; no alcanzan el umbral orientativo ni hay revisión independiente de 20. |
| Hasta dos intentos de entrenamiento o iteración en menos de un día | Desconocida | No se ha definido presupuesto o plazo para el proyecto. |
| Dos o más variantes de comportamiento necesarias | Desconocida | No se ha confirmado una necesidad por centro, idioma o producto. |

Con una respuesta conocida y cuatro desconocidas, el código explora **16 escenarios hipotéticos**: RAG puede obtener entre 0 y 5 puntos, fine-tuning completo entre 0 y 1 y PEFT entre 0 y 5. Las tres técnicas pueden figurar entre las candidatas al considerar empates. Estos rangos no son un puntaje observado ni permiten presentar un ganador como hecho. El método incluye una función de sensibilidad y está probado con un caso de empate del curso; para calcular la sensibilidad del caso real faltan las cuatro respuestas con respaldo.

La elección de RAG de este documento es por ahora una hipótesis cualitativa y debe contrastarse con los puntajes cuando existan los datos. No se ha medido el costo de preparar datos ni se ha confirmado qué corpus adicional debe incorporarse para uso real. Esas decisiones requieren revisión humana.
