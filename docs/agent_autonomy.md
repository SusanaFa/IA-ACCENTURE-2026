# Límites de autonomía de Examia — borrador del bloque 23

Fuente: https://learning-pro.skillnest.com/mod/page/view.php?id=20360. La actividad reúne clasificación de riesgo, supervisión humana y revisión de trazas; solicita respaldar el documento con ejecuciones y trazas del agente.

| Herramienta | Riesgo | Aprobación para consultar | Límites |
| --- | --- | --- | --- |
| `get_exam_rule` | Solo lectura de reglas locales | No para datos ficticios | Las reglas pendientes se indican como tales; no decide imputaciones ni rechazados. |
| `get_monthly_period` | Solo lectura y cálculo de calendario | No para datos ficticios | Devuelve límites del mes; no determina el mes de un examen. |

Las respuestas del modelo son propuestas de texto y pueden equivocarse. Una persona revisa los resultados antes de cualquier uso financiero; ni el modelo ni las herramientas aprueban pagos o cobros. No existe herramienta para escribir, modificar datos, pagar o cobrar. Cualquier futura acción de escritura o con impacto económico requerirá diseño y controles específicos, incluida aprobación humana previa; este prototipo todavía no implementa ese flujo.

`src/approval_simulation.py` contiene un ejercicio separado: una decisión explícita cambia el estado de una solicitud ficticia y solo la aprobación permite devolver un mensaje de acción simulada. Registra eventos en memoria e impide ejecutar dos veces. No está conectado al agente, no autentica a quien decide y no protege operaciones reales; no debe utilizarse como mecanismo de aprobación financiera.

## Revisión de trazas

El resultado de cada invocación incluye llamadas y resultados de herramientas y respuesta final; la memoria es temporal y se pierde al finalizar el proceso. La traza `docs/evidencias/ensayo_gemini_2.jsonl` registra una ejecución real con modelo y datos ficticios; no es un registro auditado. Revisar herramienta elegida, parámetros, resultado, respuesta y si se señaló una regla pendiente; la traza no demuestra el razonamiento interno ni una aprobación financiera. No introducir datos reales o sensibles en el prototipo.

Si aparece una llamada incorrecta, una repetición inesperada o una afirmación que no procede de las herramientas: detener el uso de la herramienta afectada, conservar la traza ficticia, revisar argumentos y resultados, ajustar la descripción o el prompt y repetir las pruebas antes de habilitarla otra vez. Revisar toda acción que eventualmente tenga riesgo alto y una muestra periódica de las demás. No existe todavía ninguna herramienta de riesgo alto en el agente.

## Estado

La revisión académica está pendiente. Una ejecución con modelo real está documentada en el registro de trabajo; no garantiza el comportamiento en todos los casos. La presencia de controles documentados no equivale a validación de seguridad ni a autorización operativa.
