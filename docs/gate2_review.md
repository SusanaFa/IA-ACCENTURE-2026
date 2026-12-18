# Gate 2 — revisión inicial de Examia

Revisión de las tres páginas oficiales: [rúbrica y autochequeo](https://learning-pro.skillnest.com/mod/page/view.php?id=20481), [ensayo integrado](https://learning-pro.skillnest.com/mod/page/view.php?id=20482) y [actividad core](https://learning-pro.skillnest.com/mod/page/view.php?id=20483). Abrirlas puede actualizar su marca de visualización; no se ha realizado ninguna entrega. Este documento no es una calificación ni una aprobación del curso.

## Rúbrica y condiciones obligatorias

La rúbrica establece seis dimensiones y un mínimo del 80 % ponderado: pipeline funcional 25 %, recuperación y citación 15 %, costo y latencia 10 %, personalización 15 %, observabilidad 15 %, y seguridad y gobernanza 20 %. Además, cuatro condiciones son no compensables. No se asignan puntajes numéricos sin evaluación sustentada.

| Condición | Evidencia disponible | Lo que falta comprobar |
| --- | --- | --- |
| Flujo integrado sin excepciones | `tests/test_gate2.py` prueba el flujo simulado; el ensayo real actual completó ocho consultas con datos ficticios y selección local del prompt. | Comprobar el recorrido en una instalación limpia y el filtro con documentos adversariales. |
| Respuestas con fuentes | El flujo exige al menos un nombre `.txt` recuperado y rechaza referencias `.txt` ajenas. Las pruebas simuladas cubren ausencia, fuentes inventadas y combinaciones; ocho consultas reales posteriores pasaron con citas. | El control de nombres no verifica que cada afirmación esté respaldada por el contenido; formatos distintos pueden exigir revisión humana. La muestra real no ejercitó el rechazo de una cita inválida. |
| Logs sin datos sensibles en texto plano | Las pruebas inspeccionan eventos del logger propio con datos ficticios en los caminos normal, cita inválida, contexto sospechoso y error. | No se auditaron todos los logs de dependencias o proveedor ni la consola de excepciones. `rag_trial` guarda preguntas y respuestas en JSONL y Chroma conserva documentos: no usar el prototipo con datos reales. Las huellas de nombres predecibles tampoco son anonimización. |
| Supervisión humana que pause y reanude | El autochequeo prueba el grafo; la usuaria revisó el prompt y lo aprobó mediante la interfaz local antes del ensayo real. | La selección local es falsificable y no autentica a quien aprueba; no es una puerta segura de producción. |

El autochequeo usa las funciones reales del proyecto, pero embeddings y respuesta programados. La cita esperada del modelo simulado es deliberada: **cuatro pruebas aprobadas no acreditan que las cuatro condiciones se cumplan en general**.

```bash
python -m pytest tests/test_gate2.py -q -p no:cacheprovider
```

Resultado local observado: 4 pruebas aprobadas y una advertencia. La suite completa previa tuvo 115 pruebas aprobadas antes de agregar estas cuatro.

## Ensayo integrado real del 18 de diciembre

La usuaria revisó y aprobó localmente el prompt v2 y ejecutó el ensayo con Gemini y el corpus ficticio: `docs/evidencias/gate2_prompt_01.json` y `docs/evidencias/gate2_trial_01.jsonl`. Se creó y reabrió el índice; las ocho consultas terminaron sin excepciones. Las ocho respuestas mostradas mencionan fuentes recuperadas y sus afirmaciones principales concuerdan con los documentos revisados. La respuesta sobre liberación activó la salvaguarda explícita; la respuesta original del modelo también distinguía que el orden con la firma no está definido. Cada caso recuperó todos los fragmentos marcados relevantes en esta muestra; las etiquetas y el corpus son pequeños.

Este ensayo precede a la validación automática de nombres de citas; prueba el recorrido de entonces con API real y datos ficticios, no una instalación limpia ni la corrección general de citas. El registro del ensayo contiene preguntas y respuestas; no debe utilizarse con datos reales. Los tokens de embeddings y el costo total no se registraron. Se conserva también la decisión inicial rechazada informada por la usuaria: escribió `aprobar` en minúsculas y el programa exigía `APROBAR` exactamente; después completó la aprobación.

Posteriormente, con la validación de citas ya implementada, la usuaria reutilizó el índice en `docs/evidencias/gate2_trial_02.jsonl`. Las ocho consultas finalizaron, mencionaron fuentes recuperadas y las afirmaciones principales concuerdan con los documentos revisados. La salvaguarda de liberación se activó en el caso correspondiente. Todos los fragmentos etiquetados relevantes se recuperaron en esta muestra. Las respuestas reales no ejercitaron el rechazo de una cita inválida: ese comportamiento se comprobó con modelos simulados. El costo total sigue siendo desconocido.

## Revisión de salidas y registros

- El logger `examia.rag`, cuando se configura, emite eventos estructurados con identificadores, tiempos, conteos, huellas y nombres de patrones; no incorpora deliberadamente preguntas, respuestas ni contenido. Cuatro escenarios simulados con un correo ficticio verificaron su ausencia en ese destino. Los logs de librerías, proveedores, destinos añadidos por quien integre el código y salida de excepciones no están cubiertos por esta prueba. Una huella SHA-256 no anonimiza un nombre fácilmente adivinable.
- `rag_trial` guarda la pregunta, respuesta y respuesta original del modelo, nombres de fuentes y métricas en JSONL. Es evidencia de práctica, no un log apto para datos sensibles. El resultado retornado por el flujo también contiene esas respuestas y fuentes, y la respuesta original puede no estar validada por la salvaguarda.
- Chroma almacena fragmentos y metadatos del corpus en disco; no es un almacenamiento anonimizado. La revisión de prompt imprime el texto en la terminal y el archivo de selección contiene versión y huella. El índice y el corpus, la consola, los archivos de evidencia, los respaldos y el proveedor de IA requieren una evaluación adicional antes de cualquier uso con información real.
- No se verificaron permisos de acceso, cifrado, retención ni configuración de proveedores; el resultado de esta revisión no acredita seguridad para producción ni cumplimiento general de la condición académica.

## Otras brechas para preparar la entrega

- **Índice:** `update_index` sincroniza altas, modificaciones y bajas sin recalcular embeddings de fragmentos idénticos; las pruebas locales usan embeddings simulados. Una actualización interrumpida bloquea la apertura normal hasta reintentar. Falta probar la actualización con un proveedor real y documentar una instalación limpia. Requiere el mismo modelo de embeddings y un único escritor; no hay verificación automática del modelo ni bloqueo de concurrencia.
- **Recuperación:** se dispone de precisión y recall sobre ocho preguntas ficticias en el ensayo actual; es una muestra pequeña y dependiente de etiquetas. No se introdujeron documentos maliciosos en este ensayo, por lo que no demuestra el filtro ante ellos.
- **Costo:** hay tiempos, tokens de generación y una estimación parcial. El costo total de embeddings es desconocido; la usuaria decidió no bloquear el avance por este dato. Documentarlo no equivale a una medición completa.
- **Personalización:** hay comparación, método y muestra de formato, pero el plazo de iteración sigue indefinido; se acordó revisarlo el 18 de enero de 2027. La decisión es provisional y presenta escenarios, no una puntuación definitiva.
- **Entorno:** la usuaria informó una instalación limpia con 91 pruebas y `pip check` sin conflictos antes de declarar directamente `google-genai` y `langgraph`. Falta comprobar los requisitos finales y el flujo integrado en una copia limpia.
- **Instrucciones:** actualizar y comprobar el recorrido completo que ejecutará quien revise: instalación, creación o reapertura del índice, revisión local del prompt, consulta y verificación de fuentes y logs.

Los valores de riesgo de la matriz fueron aceptados para el prototipo ficticio, no para producción. Las reglas de imputación mensual y exámenes rechazados permanecen pendientes. No publicar ni enviar la entrega como aprobada hasta contrastar los criterios con las evidencias finales y la revisión de la usuaria.
