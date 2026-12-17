# Revisión de la cadena — Bloque 18

## Ejecuciones

Se realizaron dos corridas reales de tres etapas con
gemini-3.1-flash-lite. Se conservaron la entrada,
las respuestas intermedias y el resultado final.

Evidencias:

- evidencias/review_chain_results_20261217_031523_989739.json
- evidencias/review_chain_results_20261217_032210_319716.json

## Comparación observada

La primera corrida invirtió el rol esperado en case_19,
omitió casos y convirtió una propuesta sobre case_10
en una afirmación sobre la evaluación existente.

Después de ajustar las plantillas, la segunda corrida
conservó los diez casos en la extracción y corrigió
la interpretación del rol esperado en case_19.

## Limitaciones pendientes

- La segunda etapa pierde reservas al abreviar los hallazgos.
- En case_11 se vuelve ambiguo que la insuficiencia de
  información impide afirmar ausencia de firma.
- Se omite la reserva de case_14: información no sustentada
  no equivale a información demostrada falsa.
- El resumen atribuye a case_16 una confusión entre factura
  y pago; el hallazgo original documenta la omisión de
  comprobar pagos anteriores.
- Una propuesta de respuesta binaria requiere revisión
  para evitar conclusiones forzadas ante datos insuficientes.

## Alcance

La prueba con modelo simulado verifica tres llamadas,
transmisión entre etapas y salida textual.
No verifica fidelidad semántica.

Estas dos corridas permiten comparar resultados concretos,
pero no demostrar una mejora generalizable.
El resumen generado requiere revisión humana.
