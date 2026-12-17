# Contraste de los bloques 30–32 con Skillnest

Revisión directa del contenido principal y ejemplos de las nueve páginas del índice de la unidad, el 17 de diciembre de 2026. El identificador `20473` no aparece en el índice y `mod/page/view.php?id=20473` mostró un error. Abrir páginas puede actualizar la marca de visualización; no se envió ninguna entrega. Esta revisión no constituye una calificación académica.

## Páginas revisadas

| Bloque | Contenido | Fuente |
| --- | --- | --- |
| 30 | Costos de datos, infraestructura y tiempo | [20470](https://learning-pro.skillnest.com/mod/page/view.php?id=20470) |
| 30 | Comparación de estrategias y manejo de empates | [20471](https://learning-pro.skillnest.com/mod/page/view.php?id=20471) |
| 30 | Decisión fundamentada, puntuación y sensibilidad | [20472](https://learning-pro.skillnest.com/mod/page/view.php?id=20472) |
| 31 | Logging estructurado y trazabilidad | [20474](https://learning-pro.skillnest.com/mod/page/view.php?id=20474) |
| 31 | Inyección indirecta y mitigaciones | [20475](https://learning-pro.skillnest.com/mod/page/view.php?id=20475) |
| 31 | Instrumentación del flujo y consumo | [20476](https://learning-pro.skillnest.com/mod/page/view.php?id=20476) |
| 32 | Versiones de prompt y supervisión | [20477](https://learning-pro.skillnest.com/mod/page/view.php?id=20477) |
| 32 | Matriz y sensibilidad de riesgos | [20478](https://learning-pro.skillnest.com/mod/page/view.php?id=20478) |
| 32 | Actividad de matriz, versiones y supervisión | [20479](https://learning-pro.skillnest.com/mod/page/view.php?id=20479) |

## Bloque 30: brechas frente a la actividad

La decisión actual `docs/personalization_decision.md` compara técnicas y límites, pero no ejecuta el método de cinco preguntas ni presenta sus puntajes, ganadoras, posible empate y análisis al cambiar una respuesta. Tampoco cuantifica completamente lo necesario para ejecutar la alternativa elegida. Se deben registrar evidencias de cada respuesta antes de convertirla en `True` o `False`; no inventar frecuencia de cambios, presupuesto, necesidades de variantes o resultados de una muestra que no se haya revisado. Sí existen 16 ejemplos ficticios, menos del umbral orientativo de 200 que indica la actividad para dataset grande, pero cantidad por sí sola no acredita calidad.

La actividad presenta cuatro secciones: problema, puntajes, técnica elegida y necesidades para ejecutarla. La lección de costos distingue etiquetado, infraestructura y tiempo; consultar un trabajo de tuning real es opcional y depende de que exista uno. No se ha enviado un trabajo de tuning para Examia.

## Bloque 31: brechas frente a la actividad

El flujo actual genera un identificador por consulta, eventos JSON básicos y tokens de entrada/salida; filtra algunos patrones antes del prompt y evita invocar el modelo si no queda contexto. No usa `contextvars`, no registra de forma explícita cantidad recuperada y limpia, ni identifica cada fragmento descartado y el motivo, y no registra `total_tokens` como campo separado. La actividad pide correlacionar eventos por contexto de ejecución y demostrar dos consultas separadas, datos limpios y maliciosos, y los tres campos de tokens usando una respuesta simulada. Las lecciones también muestran callbacks de LangChain, longitud o huella para evitar datos sensibles, separación de roles y delimitación explícita del contexto.

El filtro de patrones actual es limitado y no cubre necesariamente todos los patrones mostrados en el curso. Una fuente sospechosa descartada junto a una fuente limpia no detiene actualmente toda la respuesta; la lección de matriz señala revisión humana en el caso sospechoso, por lo que esa conducta debe contrastarse y definirse antes de afirmar cumplimiento. Los registros no se configuran de forma persistente por defecto. Las pruebas actuales no demuestran resistencia general a inyecciones ni equivalen a una auditoría de producción.

## Bloque 32: brechas frente a la actividad

El proyecto conserva dos textos reales de prompt y huellas, además de un grafo con pausa y pruebas de aprobación y rechazo. Falta un registro de metadatos de versiones —autor, fecha, motivo y modelo validado cuando se conozca—, una operación de última versión y una comparación visible entre textos. No atribuir autores ni fechas desconocidos como hechos.

El flujo local exige una selección con huella, pero el archivo puede fabricarse fuera del grafo y no autentica a quien aprueba; el checkpointer es solo en memoria. El material muestra `interrupt`, revisión de solicitudes pendientes, identificadores únicos, rechazo y, como opción para persistencia entre procesos, SQLite. La actividad practica aprobación y rechazo; para un despliegue de producción la lección pide persistencia y controles adicionales. No existe despliegue de producción en Examia.

La matriz `docs/ai_risk_matrix.md` contiene siete riesgos concretos, pero usa categorías cualitativas. La actividad pide probabilidad e impacto de 1 a 5, producto, categoría con cortes del curso (15, 9 y 4), identificación de riesgos al límite mediante cambios de un punto y supervisión humana concreta para riesgos altos o críticos. Las puntuaciones son juicios de riesgo, no mediciones; deben justificarse y revisarse, no presentarse como hechos observados. Al menos dos mitigaciones deben señalar trabajo ya implementado y su bloque.

## Estado

Este documento conserva el contraste original. Posteriormente se implementaron el método de puntuación con respuestas desconocidas, trazas con `contextvars` y motivos de descarte, matriz numérica y comparación y metadatos de versiones. El estado de esos avances y sus límites se registra en `docs/work_log.md`; las cuatro respuestas sin evidencia del bloque 30 siguen pendientes y las puntuaciones de riesgo son provisionales. No se acredita una aprobación académica ni un control de producción.
