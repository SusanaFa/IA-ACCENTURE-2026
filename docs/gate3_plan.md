# Preparación del Gate 3 — estado provisional

La [actividad oficial](https://learning-pro.skillnest.com/mod/page/view.php?id=25364) describe ocho dimensiones con pesos de 10, 25, 15, 15, 10, 10, 5 y 10 puntos, respectivamente: problema y arquitectura; funcionamiento integral; IA y RAG; API y Docker; pruebas; riesgos y trazabilidad; documentación; demostración y defensa. El umbral descrito es 60/100. Los criterios no compensables que muestra la actividad son una propuesta del equipo docente pendiente de confirmación; no se consideran automáticamente definitivos.

| Entregable | Evidencia disponible | Pendiente |
| --- | --- | --- |
| Código y contenedores | Suite local: 180 pruebas aprobadas; composición temporal reconstruida: servicios sanos y 15 escenarios repetidos correctamente. | La revisión en frío de esta versión desde un clon limpio sigue pendiente. |
| README técnico | Instrucciones de Docker y Python, decisiones y límites enlazados. | Revisión y transferencia por otra persona; prueba en frío de la versión final. |
| Matrices de prueba y riesgo | Matriz final 8/8 con registro verificado; 24 pruebas de evidencia de riesgos aprobadas. | Revisar riesgos residuales y aceptación con una persona; no inventar puntajes. |
| Demostración en vivo | Pasos propuestos en `docs/defensa.md`. | Ensayo medido, respaldo y demostración por la usuaria. |
| Presentación ejecutiva | [Contenido propuesto para cinco diapositivas](presentacion_gate3.md) y guion de defensa. | Pasar el contenido a una presentación visual y ensayarla con una persona. |

La revisión asistida por IA es una referencia y no reemplaza la revisión por un par. No hay puntaje ni aprobación académica asignados. La ausencia general de secretos no se ha demostrado y no se ha leído `.env`. La ejecución local utiliza datos ficticios; no demuestra seguridad de producción, conciliación financiera real ni desempeño de Gemini dentro de Compose.
