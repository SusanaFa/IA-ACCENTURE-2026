# Bitácora de ajustes — bloque 40

La primera corrida tuvo 12/12. Se añadieron tres controles y la línea de base ampliada tuvo 13/15; se conservaron ambas evidencias. Cada ajuste siguiente se midió con los mismos 15 escenarios y se probó primero con una prueba parcial que falló.

| Iteración | Escenario / falla | Hipótesis | Cambio | Antes | Después | Decisión |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | C-04: pregunta sobre cantidad recibe contenido general | El corpus no contiene recuentos de operaciones | El recuperador simulado solicita revisión para preguntas cuantitativas | 13 de 15 | 14 de 15 | Conservado; `integral_iteracion_01.jsonl` |
| 2 | C-05: «rechazo» no recupera la regla pendiente | Falta esa variante explícita | Se añade «rechazo» a los términos del documento de pendientes | 14 de 15 | 15 de 15 | Conservado; `integral_iteracion_02.jsonl` |

La repetición `integral_repeticion_01.jsonl` obtuvo 15 de 15 y los mismos resultados estructurados. Estas reglas son heurísticas limitadas al modo simulado; no demuestran comprensión general ni validan cálculos o hechos reales.
