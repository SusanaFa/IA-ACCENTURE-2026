# Plan de trabajo: bloques 21–23

## Estado actual — 2026-12-18

- Bloques 42–45 y Gate 3: se contrastaron las 15 páginas oficiales; la suite local pasó con 180 pruebas, la matriz registró 8/8 y la composición temporal pasó la comprobación de 15 escenarios. Se prepararon evidencia de riesgos, ejemplos de API, decisiones, límites y borradores de defensa y diapositivas. Faltan revisión humana de riesgos, verificación desde clon limpio, transferencia, presentación visual y ensayo; algunos verificadores conservan condiciones sin evaluar. Véase `docs/course_review_42_45.md`.

- Verificadores 38–41: hay autochequeos adaptados y contraste en `docs/revision_verificadores_38_41.md`. Parciales pasa 5/5 con 13 pruebas; entrega espera revisión humana, ejecución en vivo está pendiente y registro detecta cambios de pruebas posteriores al commit. Las comprobaciones de secretos no se evaluaron.

- Bloques 38–41: composición ejecutada con datos ficticios; línea de base de 13/15, dos ajustes hasta 15/15 y repetición idéntica. La reproducción técnica desde un clon remoto `e6636a5` tuvo 155 pruebas y 15 escenarios aprobados; usó etiquetas de imagen separadas. Sigue pendiente la revisión cruzada humana. Véanse `docs/course_review_38_41.md` y `docs/revision_copia_limpia.md`.

- Bloque 37: siete controles estáticos y seis comprobaciones de imagen pasaron con Docker 29.7.2; los 12 casos HTTP funcionaron en el contenedor temporal. Evidencia y límites en `docs/registro_bloque_37.md`. Falta revisión de la usuaria y aprobación académica; no se probó RAG real dentro del contenedor.

- Módulo 3, bloques 33–36: ficha, autorrevisión, API local y tabla de casos preparados. Pruebas finales autorizadas: 145 pruebas internas aprobadas y 12 casos HTTP locales aprobados, sin consulta RAG real en el servicio. Presupuesto y costo actual sin confirmar; verificadores académicos, contenedor y revisión académica pendientes. Véase `docs/course_review_33_36.md`.

- Gate 2: revisión inicial de las tres páginas y cuatro autochequeos locales simulados en `docs/gate2_review.md`; quedan brechas de integración y evidencia final. No hay aprobación académica acreditada.
- Contraste oficial de las nueve páginas 30–32 completado: `docs/course_review_30_32.md` detalla requisitos, brechas originales y mejoras posteriores. La usuaria aceptó los puntajes iniciales de riesgo para el prototipo; sigue pendiente comprobar el plazo del bloque 30 y documentar los controles necesarios para producción.
- Bloque 32: la usuaria aceptó las puntuaciones iniciales de siete riesgos para el prototipo ficticio; deben revisarse si cambia el alcance. Hay sensibilidad, dos versiones de prompt con huella y comparación, y revisión interactiva local. El archivo de selección puede fabricarse y no autentica a quien aprueba; falta una puerta segura con identidad y auditoría para un eventual despliegue real.
- Bloque 31: trazabilidad con `contextvars`, conteos y motivos de descarte, y filtro heurístico con pausa ante sospecha; pruebas locales y limitaciones en `docs/rag_observability.md`.
- Bloque 30: método del curso implementado, con cuatro respuestas conocidas según la usuaria y la muestra ficticia. El plazo de iteración sigue indefinido: quedan dos escenarios y la decisión continúa siendo provisional.
- Bloque 29: dataset ficticio de 16 ejemplos y validador preparados, aprobados por la usuaria y registrados en el commit local `1ddb2ca`. No hay entrenamiento ni evaluación de un modelo personalizado.
- Bloques 21–23: agente clásico y dos herramientas, memoria y documento de autonomía preparados; existe una corrida real con datos ficticios. La aprobación simulada es un ejercicio separado y la revisión académica sigue a cargo de la usuaria.
- Bloques 24, 26 y 27: índice Chroma, recuperación y evaluación implementados. La corrida real con el corpus corregido cubre ocho consultas; una salvaguarda limitada se aplicó al caso de liberación. Las respuestas siguen sujetas a revisión humana.
- Bloque 25: réplica guiada ejecutada en una carpeta temporal con embeddings reales y cinco elementos recuperados al reabrir el índice. El ejercicio no se entrega ni se commitea, según la actividad.
- Bloque 28: tiempos y tokens de generación registrados, y costo de generación estimado de manera parcial. No se registraron tokens de embeddings y el costo total permanece desconocido. En una copia y entorno nuevos del mismo equipo, la usuaria confirmó Python 3.14.7, 91 pruebas aprobadas y `pip check` sin conflictos.
- La usuaria decidió continuar sin esperar la medición del costo total de RAG. La copia limpia se verificó antes de declarar directamente `google-genai==3.9.0` para el bloque 29.
- Los índices Chroma locales y la réplica de práctica no se añaden al repositorio. El estado de commits y sincronización se comprueba con `git status -sb`.

Las secciones siguientes conservan el plan y las decisiones en orden histórico; cuando difieran de este resumen, prevalece el estado actual y el registro de trabajo.

Plan inicialmente aprobado por la usuaria. La revisión parcial de las páginas oficiales de Skillnest identificó ajustes, resumidos al final. Aún falta revisar su contenido completo antes de afirmar cumplimiento académico.

## Bloque 21: agente y herramientas

- Objetivo: consultar reglas de Examia mediante un agente y herramientas locales. Depende de las reglas y del manejo de errores del Bloque 20.
- Ejemplo del profesor: herramientas, `create_tool_calling_agent`, `AgentExecutor` y pasos intermedios. Fuente: https://github.com/NestorRiberoPUJ1/IA_Accenture_2026/blob/main/Modulo_2/Bloque21/agente.py
- Propuesta: reutilizar `get_exam_rule`, inyectar el modelo y exponer los pasos intermedios. Evaluar una segunda herramienta solo si aporta utilidad. Verificar las dependencias instaladas antes de elegir la implementación.
- Aceptación: pruebas locales de respuesta directa, llamada a herramienta, transmisión de resultados y errores; suite completa aprobada y límites documentados.
- Evidencia: resultados reales de las pruebas locales; un ensayo con Gemini queda sujeto a autorización previa.
- Estado: herramienta inicial creada y probada; agente pendiente. Propuesta provisional: declarar `langchain==1.5.3` para usar `langchain.agents.create_agent`, una alternativa a las interfaces clásicas del ejemplo. Esa versión ya existe en el entorno y `pip check` no detectó conflictos con lo instalado, incluido `langchain-core==1.9.3` y `langchain-google-genai==4.6.0`. Esto no demuestra instalación limpia ni funcionamiento del agente. `langchain_classic`, usado por el profesor, no está instalado. No se ha cambiado `requirements.txt` ni instalado nada. Decisiones pendientes: validar la consigna, confirmar la interfaz académica requerida, autorizar cualquier instalación y evaluar una segunda herramienta.

## Bloque 22: memoria por sesión

- Objetivo: mantener el contexto ficticio de una conversación y separar sesiones. Depende del agente del Bloque 21.
- Ejemplo del profesor: esquemas de herramientas e historial en memoria con `RunnableWithMessageHistory`. Fuente: https://github.com/NestorRiberoPUJ1/IA_Accenture_2026/blob/main/Modulo_2/Bloque22/agente_memoria.py
- Propuesta: memoria temporal en proceso, sin persistencia ni datos reales.
- Aceptación: pruebas de continuidad, aislamiento y sesión nueva; suite completa aprobada.
- Evidencia: resultados locales simulados y documentación de que el historial se pierde al finalizar el proceso.
- Estado: pendiente. Decisiones: compatibilidad técnica y consigna académica.

## Bloque 23: trazabilidad y aprobación humana

- Objetivo: observar el recorrido y practicar una decisión humana antes de una acción simulada. Depende del agente y, para trazas por sesión, de la memoria.
- Ejemplos del profesor: registro de pasos y aprobación de una acción sensible. Fuente: https://github.com/NestorRiberoPUJ1/IA_Accenture_2026/tree/main/Modulo_2/Bloque23
- Propuesta: trazas con datos ficticios y flujo de aprobación simulado, sin operaciones financieras reales. Definir y limitar campos antes de guardar trazas.
- Aceptación: pruebas de trazas, aprobación, rechazo y ausencia de aprobación; la acción simulada no se ejecuta sin aprobación; suite completa aprobada.
- Evidencia: resultados de pruebas simuladas y documentación de límites.
- Estado: pendiente. Decisiones: formato mínimo de traza y consigna académica.

## Ajuste tras consultar Skillnest (2026-12-17)

- Bloque 21: la actividad solicita al menos dos herramientas propias y muestra una base con `langchain_classic`. Se preparó un prototipo con dos herramientas usando `langchain.agents.create_agent`: es una alternativa, no una réplica de la interfaz docente. La usuaria autorizó declarar `langchain==1.5.3`; falta comprobar una instalación limpia y la aceptación académica de esta interfaz.
- Bloque 22: la actividad integra herramienta personalizada con parámetros estructurados y memoria. `get_monthly_period` incorpora validación estructurada; la memoria del prototipo es temporal y por sesión. No se ha comprobado el texto completo de la consigna.
- Bloque 23: la actividad core solicita un documento que reúna clasificación de riesgos, supervisión humana y revisión de trazas. Véase `docs/agent_autonomy.md`. Existe una simulación aislada de aprobación, rechazo y ejecución ficticia, sin conexión al agente ni acciones de escritura reales.
- Pendiente transversal: completar la lectura de las páginas, revisar los criterios de entrega y realizar cualquier prueba real solo con autorización. Las pruebas locales no acreditan aprobación académica.

La descripción provisional anterior de la dependencia es histórica: `langchain==1.5.3` ya se declaró tras la autorización de la usuaria. `langgraph` se utiliza como dependencia transitiva; su instalación limpia y compatibilidad reproducible aún no se han verificado.

## Contraste adicional con las actividades oficiales

- La actividad 21 indica expresamente `create_tool_calling_agent`, `AgentExecutor` y `return_intermediate_steps=True`, más al menos dos invocaciones reales que activen las herramientas por separado. `src/exam_classic_agent.py` implementa esa interfaz y está probado con respuestas programadas; estas no prueban elección autónoma. La usuaria autorizó instalar y declarar `langchain-classic==1.1.0`. Las llamadas reales a API siguen requiriendo autorización.
- La actividad 22 muestra `RunnableWithMessageHistory`, un esquema con descripciones por parámetro, una conversación de dos turnos que use el contexto y aislamiento entre sesiones. El agente clásico usa esa memoria y las pruebas validan el aislamiento, pero las respuestas programadas no demuestran que un modelo real use contexto. La biblioteca advierte que esta interfaz y el historial en memoria están obsoletos; se conservan para seguir el curso.
- La actividad 23 solicita revisar trazas persistentes y documentar conducta, supervisión y acciones correctivas. `src/exam_agent_demo.py` puede generar JSONL con datos ficticios; no equivale a una traza de un modelo real. Ninguna herramienta actual tiene impacto económico; el ejercicio de aprobación separado no debe presentarse como control de una herramienta del agente.

La usuaria autorizó posteriormente las pruebas reales con API. El proceso disponible no tenía una variable de credencial configurada, por lo que no se llamó a Gemini. `src/exam_classic_trial.py` deja preparado el ensayo; falta ejecutarlo con la credencial configurada en el entorno y revisar sus resultados.

Actualización: la usuaria ejecutó el ensayo en su terminal. La traza `docs/evidencias/ensayo_gemini_2.jsonl` muestra las dos herramientas esperadas, continuidad en la misma sesión y ausencia del nombre ficticio en otra sesión. La revisión corresponde a una sola ejecución real. La sección anterior describe el estado previo a esa ejecución.

## Avance inicial de los bloques 24–26

- Bloque 24: la actividad visible solicita indexar al menos cinco documentos cortos, generar embeddings reales y persistirlos en Chroma. Hay cinco documentos de práctica y división local con metadatos de fuente. Aún no hay embeddings ni vector store; `langchain-chroma` y `chromadb` no están instalados. La autorización anterior de uso de Gemini correspondía al ensayo de agentes, no a una nueva indexación.
- Bloque 25: la actividad se titula réplica guiada de indexación y depende del vector store; su contenido completo aún no se ha podido examinar. Pendiente revisar y ejecutar los pasos específicos.
- Bloque 26: la actividad visible solicita recuperar fragmentos del índice y construir un prompt que cite fuentes, con recuperación semántica real. Hay una función para preparar el contexto de documentos ya recuperados y un prompt, pero no hay recuperador ni generación de respuesta. La presencia de instrucciones de cita no garantiza que un modelo cite bien.
- `langchain-text-splitters` está disponible como dependencia transitiva de `langchain-classic`; su instalación limpia y una declaración directa están pendientes de revisión. Las actividades se consultaron parcialmente y pueden contener requisitos adicionales.

Actualización: Chroma y el divisor se instalaron y declararon; hay índice persistente probado con embeddings simulados, un flujo de recuperación y generación, y ocho casos de evaluación por identificador de fragmento. El ensayo real y la revisión de todas las actividades permanecen pendientes. La instalación limpia aún no está verificada.

Consulta adicional de la actividad 25: la réplica utiliza un corpus de ejemplo del curso y la página indica que no se entrega ni se commitea. El corpus propio de Examia no sustituye esa réplica. Aún debe ejecutarse y comprobarse la réplica guiada según la lección.

Actualización del bloque 25: la usuaria ejecutó la réplica en una carpeta temporal separada. Su salida informó cinco fragmentos, 490 caracteres, ninguno vacío ni duplicado, y cinco elementos al reabrir el índice con embeddings reales, tal como indica la actividad. No se incluye el ejercicio en Git. La descripción anterior corresponde al estado previo a esa ejecución.

Una ejecución real de ocho casos quedó registrada en `docs/evidencias/rag_trial_01.jsonl`; el recall etiquetado fue 1,0 y la precisión media 0,375, pero una respuesta interpretó incorrectamente la relación entre firma y liberación. Tras ajustar el prompt, la repetición `rag_trial_caso_02.jsonl` aún es ambigua. Ambos resultados se conservan; queda pendiente resolver el error y verificar de nuevo con Gemini. El costo total no se conoce por falta de conteos de embeddings y tarifas.

Actualización: se corrigió la fuente ambigua y se repitieron los ocho casos con un índice nuevo; véase `docs/evidencias/rag_trial_02.jsonl`. En el caso de liberación tanto la respuesta original como la mostrada describieron correctamente la regla observada; para la mostrada se aplicó una salvaguarda textual limitada. El resultado no garantiza que otras formulaciones o futuras respuestas sean correctas. La réplica guiada del bloque 25 y la estimación completa de costos siguen pendientes.

Se revisó el costo de `rag_trial_02.jsonl`: `docs/rag_cost_review.md` calcula una estimación parcial de generación con tarifas publicadas; falta contabilizar embeddings y confirmar las tarifas aplicables antes de estimar el costo total. El párrafo anterior sobre la réplica corresponde al estado previo a su ejecución documentada más arriba.
