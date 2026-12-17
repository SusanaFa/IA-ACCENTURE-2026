# Revisión del enrutador de soporte — Bloque 19

## Evidencia

Archivo:
evidencias/support_router_results_20261217_034925_977990.json

Se ejecutaron cuatro mensajes ficticios con
gemini-3.1-flash-lite.

## Clasificación y rutas

Las cuatro categorías observadas coincidieron con las
expectativas definidas antes del ensayo.

Las categorías question, complaint y suggestion seleccionaron
sus rutas correspondientes. La categoría unknown seleccionó
la respuesta fija de respaldo.

La ruta guardada se deriva de la etiqueta del clasificador
según las condiciones del código; no es un registro independiente
de la ejecución de la rama.

## Revisión de respuestas

- question_01: utiliza la ubicación de la guía indicada
  en el contexto ficticio.
- complaint_01: reconoce el problema y solicita el mensaje
  de error y la hora aproximada. Su redacción puede sugerir
  capacidades de investigación que el prototipo no implementa.
- suggestion_01: afirma haber tomado nota de la propuesta,
  aunque no existe una función de registro de sugerencias.
  Incumple la restricción de no afirmar acciones realizadas.
- unknown_01: solicita aclaración mediante la respuesta fija.

## Alcance y limitaciones

Cuatro coincidencias en cuatro casos no permiten estimar
el desempeño general del clasificador.

Las pruebas simuladas verifican conexiones, normalización,
selección exclusiva de rutas y respaldo sin segunda consulta.
No garantizan la calidad semántica de las respuestas reales.

El contexto es ficticio y no certifica funcionalidades de Examia.
Las respuestas generadas requieren revisión humana.

## Segunda corrida y comparación

Evidencia:
evidencias/support_router_results_20261217_035406_482648.json

Se reforzaron las instrucciones sobre las capacidades del
prototipo y las restricciones de las rutas complaint y suggestion.

Las cuatro clasificaciones volvieron a coincidir con las
expectativas. El mensaje ambiguo seleccionó el respaldo.

En esta corrida, la respuesta a la sugerencia dejó de afirmar
que la propuesta había sido registrada y no prometió acciones.

Persisten estas limitaciones:

- La respuesta de queja invita a compartir antecedentes para
  su evaluación, aunque el prototipo no conecta con un equipo
  humano ni implementa un canal de derivación.
- La respuesta de sugerencia añade instrucciones sobre errores
  de carga que no son relevantes para el mensaje recibido.

La comparación muestra una mejora concreta en esta ejecución,
pero no demuestra que el comportamiento sea estable.
