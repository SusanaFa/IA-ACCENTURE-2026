# Matriz de riesgos de IA generativa — Examia

Alcance: prototipo de consulta y RAG con corpus de práctica, sin acceso a reportes reales ni ejecución de pagos. La probabilidad y el impacto siguientes son juicios de 1 a 5, no mediciones estadísticas. La usuaria consideró razonables los valores iniciales el 18 de diciembre de 2026 para este alcance; deben reconsiderarse antes de usar datos reales. La categoría usa los cortes orientativos del curso: crítico ≥15, alto ≥9, medio ≥4 y bajo <4. Una persona debe revisar las respuestas antes de cualquier decisión financiera.

## Escala propuesta para revisión

| Valor | Probabilidad en el alcance actual | Impacto si ocurre |
| --- | --- | --- |
| 1 | Muy poco probable con los datos y controles actuales. | Insignificante: inconveniente fácil de corregir, sin afectar una decisión. |
| 2 | Poco probable, aunque posible. | Bajo: requiere una corrección acotada y no implica una decisión financiera. |
| 3 | Posible; existe una vía plausible o ya se observó un caso comparable. | Moderado: interrumpe el trabajo o requiere revisión adicional. |
| 4 | Probable si se usa el sistema sin controles adicionales. | Alto: podría afectar una decisión importante o exponer información sensible. |
| 5 | Muy probable o repetido en condiciones comparables. | Crítico: podría ocasionar un cobro o pago incorrecto o una exposición grave de información. |

Estas descripciones guían una conversación; no representan porcentajes ni datos observados para cada fila. Las calificaciones fueron aceptadas por la usuaria como valores iniciales del prototipo. Al pasar a datos reales o a operación, volver a estimar cada riesgo: por ejemplo, la probabilidad baja de exposición se refiere al corpus ficticio actual, no a pacientes o centros reales.

| Riesgo | Probabilidad × impacto | Categoría | Mitigación y supervisión humana |
| --- | --- | --- | --- |
| Respuesta incorrecta sobre firma o liberación | 3 × 5 = 15 | Crítico | Fuente corregida y salvaguarda limitada (24–26); revisar antes de decidir cobro o pago. |
| Regla pendiente presentada como confirmada | 3 × 5 = 15 | Crítico | Las fuentes identifican imputación y rechazados pendientes (21, 24); una persona define la regla antes de calcular. |
| Inyección en documento recuperado | 3 × 5 = 15 | Crítico | Filtro y pausa ante sospecha (31); una persona revisa el documento antes de continuar. |
| Cita que no respalda una afirmación | 3 × 4 = 12 | Alto | Fuentes y trazas (26, 31); una persona contrasta afirmación y fuente. |
| Exposición de información en registros | 1 × 5 = 5 | Medio | Eventos sin contenido (31); revisar acceso antes de usar datos reales. La probabilidad es baja solo para el prototipo ficticio actual. |
| Selección de prompt fabricada fuera de revisión | 2 × 5 = 10 | Alto | Huella y pausa local (32); verificar identidad y aprobación antes de cualquier despliegue. El archivo aún puede fabricarse. |
| Costos o latencia inesperados | 2 × 3 = 6 | Medio | Medición parcial (28, 31); una persona revisa cuota y facturación antes de ampliar uso. |

Las siete filas quedan **al límite**: variar un punto la probabilidad o el impacto puede cambiar la categoría. `python -m src.risk_matrix` calcula puntajes y sensibilidad; revisar nuevamente los valores cuando cambie el alcance o se disponga de más evidencia. Los riesgos críticos y altos incluyen un punto concreto de supervisión. El valor 1 de exposición refleja solo el alcance ficticio actual, no una estimación para producción.

## Seguimiento

La persona responsable revisa errores y evidencias, suspende el uso del componente afectado y acuerda una corrección antes de volver a probar. Los controles aquí descritos reflejan el prototipo, no una aprobación de seguridad ni una habilitación operativa. La fecha de imputación y los rechazados continúan pendientes de definición.
