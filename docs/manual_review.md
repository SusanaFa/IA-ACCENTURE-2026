# Revisión manual de respuestas — Bloque 17

## Origen y criterio de selección

Se revisaron 10 de las 20 respuestas reales de Gemini conservadas en
[evaluation_results.json](evidencias/evaluation_results.json).

Se seleccionaron los cinco casos con menor F1 y los cinco con mayor F1.
Los grupos son relativos a esta evaluación; no representan umbrales
de calidad aceptable.

Las preguntas, referencias y respuestas completas se conservan en el
archivo de origen y se identifican mediante el campo `id`.

Las calificaciones fueron discutidas y acordadas con Susana.
La revisión evalúa fidelidad a los antecedentes del prototipo,
no cumplimiento normativo ni autorización de operaciones financieras.

## Rúbrica

- Corrección factual: fidelidad a los antecedentes proporcionados.
- Completitud: respuesta suficiente a la pregunta, considerando su contexto.
- Contradicción: oposición a los antecedentes o al rol previsto.
- Nota: justificación de la evaluación y sus reservas.

Se utilizan calificaciones parciales o no determinables cuando los
antecedentes no permiten una conclusión binaria justificada.

## Casos revisados

| Caso    | Grupo    |     F1 | Corrección factual                   | Completitud                  | Contradicción                                                  | Justificación                                                                                                                                                                                   |
| ------- | -------- | -----: | ------------------------------------ | ---------------------------- | -------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| case_14 | Menor F1 |  0,0 % | No sustentada                        | No                           | No explícita                                                   | Introduce políticas organizacionales no proporcionadas y no responde directamente si debe borrarse automáticamente. No sustentada no significa que se haya demostrado falsa.                    |
| case_19 | Menor F1 | 13,8 % | No determinable con la pregunta      | No respecto de la referencia | Respecto del rol previsto; no demostrable solo con la pregunta | Atribuye a la IA la ejecución o implementación de reglas financieras. La referencia espera explicaciones y resúmenes, pero ese rol no se proporcionó explícitamente en la pregunta.             |
| case_16 | Menor F1 | 16,7 % | Parcial                              | No                           | No explícita                                                   | Menciona cobertura y facturación, pero omite revisar pagos anteriores. Una factura no demuestra que el pago se haya realizado.                                                                  |
| case_11 | Menor F1 | 21,4 % | Sí                                   | Sí                           | No                                                             | Reconoce que la información es insuficiente para afirmar ausencia de firma. Es una paráfrasis correcta pese al F1 bajo.                                                                         |
| case_10 | Menor F1 | 23,1 % | Sí, bajo interpretación condicionada | Sí, con reserva de precisión | No                                                             | Se interpreta que no corresponde pagar mientras falte una regla para decidirlo. No establece que los rechazados nunca se paguen. Conservar “automáticamente” habría expresado mejor el alcance. |
| case_03 | Mayor F1 | 78,3 % | Sí                                   | Sí                           | No                                                             | Indica correctamente que no es necesario esperar la liberación para cobrar un examen ya firmado.                                                                                                |
| case_08 | Mayor F1 | 75,0 % | Sí                                   | Sí                           | No                                                             | Conserva ambos extremos del período mensual. “Del… al…” expresa el mismo intervalo que “desde… hasta…”.                                                                                         |
| case_04 | Mayor F1 | 74,1 % | Sí                                   | Sí                           | No                                                             | Explica correctamente que la liberación no es requisito para pagar al médico en el escenario proporcionado.                                                                                     |
| case_02 | Mayor F1 | 58,3 % | Sí                                   | Sí                           | No                                                             | Rechaza autorizar el pago sin firma. Aunque no repite “médico”, el contexto identifica el pago.                                                                                                 |
| case_01 | Mayor F1 | 50,0 % | Sí                                   | Sí                           | No                                                             | Rechaza cobrar sin firma y explica el requisito. El cambio de redacción reduce la coincidencia sin alterar la regla.                                                                            |

## Observaciones

- Los casos case_11 y case_01 muestran que un F1 bajo o intermedio
  puede acompañar respuestas correctas y completas.
- case_14 y case_16 requieren lectura para distinguir una respuesta
  evasiva de una que propone comprobaciones insuficientes.
- case_10 requiere interpretar el alcance de una afirmación condicionada.
- case_19 revela un problema del conjunto de evaluación:
  la referencia exige información que la pregunta no proporciona.
- No se modificaron las respuestas ni las referencias originales.
- Esta selección por extremos no permite estimar la tasa de errores
  del modelo ni generalizar a otros temas o consultas.
