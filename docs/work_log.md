# Registro de trabajo

## 2026-12-18 — Comprobación comunicada por la usuaria

- La usuaria informó que la aplicación respondió como esperaba y que pudo detener Docker mediante el comando documentado. Sus capturas muestran el endpoint `/health`, la documentación de la API y una consulta ficticia de firma con fuente `02_firma.txt` y modo `simulated`.
- La usuaria confirmó la copia `/c/Users/DELL/Desktop/examia-revision-final` y el commit `68984ac`; la salida compartida no incluye líneas de cambios de `git status --short`. No hay una captura separada del estado inicial ni confirmación de salud de ambos contenedores; no se informó inspección de secretos. No se atribuye a esta comprobación la condición de revisión por un par ni de transferencia a otra persona. Véase `docs/verificacion_cruzada.md`.

## 2026-12-18 — Pruebas finales locales de los bloques 42–45

- Con autorización de la usuaria, la suite completa terminó con 180 pruebas aprobadas y ocho advertencias de dependencias. La matriz ficticia obtuvo 8/8; su estructura y huella se verificaron en `docs/evidencias/matriz_42_01.json`.
- Se construyeron imágenes con nombres exclusivos y se ejecutó una composición temporal con el código actual: ambos servicios sanos y 15 escenarios correctos en dos ejecuciones; pasaron EJE-1 a EJE-5. Se detuvieron los contenedores y se eliminó la red de esa composición. La configuración temporal y las imágenes aisladas se conservaron.
- El verificador de riesgos ejecutó 24 pruebas aprobadas y confirma sus dos comprobaciones estructurales; devuelve 1 porque siguen sin evaluar los riesgos residuales y la revisión completa de secretos y producción. Las verificaciones de API y decisiones pasaron; también pasaron las cinco comprobaciones parciales, con los límites del análisis estático.
- El verificador de entrega mantiene ENT-6 pendiente por falta de revisión humana y no evalúa ENT-7; el registro mantiene REG-3 pendiente porque el código cambió respecto al commit registrado y no evalúa REG-6. Ambos devuelven 1. No se leyó `.env` ni se comprobó la ausencia general de secretos. Falta revisión humana, verificación desde clon limpio, presentación visual y ensayo.

## 2026-12-18 — Desarrollo de los bloques 42–45 y preparación del Gate 3

- Se consultaron directamente las 15 páginas oficiales de los bloques 42–45 y Gate 3 y se registró el contraste en `docs/course_review_42_45.md`. La revisión asistida por IA sigue como referencia, no como revisión por un par.
- Se preparó una matriz de ocho escenarios válidos, inválidos y de borde con huella, ejecutor y verificador adaptado. Once pruebas de desarrollo de matriz y sondas pasaron con una advertencia. `verificar_matriz_defectos.py` detectó dos defectos por separado en copias temporales; el registro final de la matriz queda pendiente.
- Se añadió una salvaguarda parcial que solicita revisión si una respuesta contiene cifras ausentes del contexto recuperado. Pruebas ficticias comprueban el rechazo y reconocen el límite: la coincidencia numérica no verifica unidades ni significado, y no detecta todas las alucinaciones. No se ejecutaron ataques ni consultas contra servicios reales.
- Se generó `docs/api.md` con peticiones de TestClient en memoria y modo simulado; el verificador de ejemplos pasó una comprobación de desarrollo. Se prepararon decisiones, limitaciones, matriz de evidencia de riesgos, diario de fricción y plantilla de transferencia. Cinco comprobaciones documentales y dos pruebas de desarrollo de decisiones pasaron.
- `docs/defensa.md`, `docs/presentacion_gate3.md` y `docs/gate3_plan.md` son borradores. La herramienta para crear una presentación editable no está disponible en este entorno; se dejó el contenido de cinco diapositivas para trasladarlo a una herramienta de presentaciones. No hay presentación visual terminada, ensayo con persona, revisión cruzada humana ni aprobación académica. La prueba final, verificadores completos y registro vigente requieren trabajo adicional y autorización de la usuaria para las pruebas finales. No se leyeron credenciales ni se envió ninguna entrega.

## 2026-12-18 — Referencia de revisión asistida por IA

- La usuaria compartió un resumen y el archivo `docs/evidencias/observaciones_verificacion_cruzada.md`, que reportan seis criterios PASA sobre el commit `0d8cb4e`. El detalle señala que Claude Code realizó la revisión y pide tratarla como referencia, no como revisión por un par. No se afirma haber reproducido esos resultados ni comprobado la ausencia general de secretos. La revisión humana sigue pendiente.
- Se atendieron las observaciones: las respuestas HTTP muestran cada fuente una sola vez sin cambiar los fragmentos internos; el README lista las claves de reglas y aclara WSL 2, alternativas y reinicio condicional según la documentación de Docker. La revisión procede de una versión anterior a estos cambios.
- Verificación de desarrollo: 19 pruebas de API y modo de práctica aprobadas, con una advertencia de dependencia; incluye una prueba de fuentes únicas y conservación de los identificadores de fragmentos. No se ejecutó una nueva prueba final con contenedores ni Gemini.

## 2026-12-18 — Adaptación de verificadores de entrega, ejecución y registro

- Se añadieron `verificar_entrega.py`, `verificar_ejecucion.py` y `verificar_registro.py` como autochequeos propios, no como reproducción de los scripts oficiales. El de ejecución mapea categorías inglesas a las del curso sin modificar escenarios ni evidencias. Se preparó `docs/registro_academico_41.md` desde resultados existentes y se corrigió una pérdida de tildes detectada durante su creación.
- Ensayos de desarrollo sin servicios ni credenciales: ENT-1 a ENT-5 pasan, ENT-6 falla por revisión humana pendiente y ENT-7 no se evaluó. EJE-1, EJE-2, EJE-4 y EJE-5 pasan sobre evidencia guardada; EJE-3 en vivo queda pendiente. REG-1, REG-2, REG-4 y REG-5 pasan; REG-3 falla ante pruebas modificadas después del commit registrado y REG-6 no se evaluó. Los tres programas devuelven código 1 mientras haya condiciones pendientes.
- Cinco pruebas de desarrollo de casos negativos de los verificadores pasaron. Se preparó `verificar_ejecucion_stack.py` para ejecutar EJE en una composición temporal, pero no se ha ejecutado; también se permitieron rutas alternativas de evidencia y registro. No se leyó ni examinó `.env`; los autochequeos no acreditan ausencia de secretos ni revisión académica.

## 2026-12-18 — Contraste de verificadores 38–41

- Se volvieron a consultar directamente las cuatro actividades y se registraron las reglas ENT, PAR, EJE y REG y sus brechas en `docs/revision_verificadores_38_41.md`. La revisión cruzada sigue pendiente; no se ha leído `.env` ni se afirma una inspección completa de secretos.
- Se añadieron tres pruebas de límites y contrato para que cada uno de los cuatro archivos parciales declarados tenga al menos tres pruebas. Resultado: 13 pruebas parciales aprobadas.
- Se añadió `verificar_parciales.py`, un autochequeo adaptado a los nombres y formato de Examia. Sus cinco comprobaciones pasaron; el análisis de aislamiento es limitado y la última lee la tabla, sin repetir los defectos. Los otros verificadores académicos siguen pendientes y no se afirma aprobación del curso.

## 2026-12-18 — Opción de revisión sin Docker

- A petición de la usuaria se añadió al README un recorrido alternativo con Python, dos terminales y modo simulado, con sus propios puertos y pasos de apagado. Se distingue de la comprobación académica de Docker y Compose.
- La guía se contrastó con las variables y puertos declarados en el código; todavía no se ha ejecutado de principio a fin desde una copia nueva. No se modificó la aplicación ni se usaron credenciales.

## 2026-12-18 — Reorganización del README

- Por solicitud de la usuaria se reorganizó el README como una guía breve: alcance y reglas, requisitos, arranque, comprobación, apagado, pruebas y enlaces a documentación. La demostración principal usa el modo simulado y no requiere Gemini.
- El contenido anterior, incluidos los cambios locales de preparación de la revisión cruzada, se conservó en `docs/readme_historico_bloques_1_41.md` como referencia histórica. Sus cifras y estados describen momentos anteriores y no deben confundirse con el estado actual.
- El cambio es documental: no se ejecutaron nuevas llamadas a API ni pruebas finales. La revisión cruzada humana continúa pendiente.

## 2026-12-18 — Suite en entorno limpio

- Finalizó la instalación de `requirements.txt` en un entorno nuevo dentro del clon `e6636a5`. `pip check` no encontró conflictos y la suite obtuvo 155 pruebas aprobadas con 8 advertencias.
- Se repitieron los 15 escenarios con el cliente del entorno recién instalado y las imágenes reconstruidas: 15/15. Evidencia adicional `docs/evidencias/revision_limpia_02.jsonl`. El proyecto Compose exclusivo se detuvo. Se usó un archivo auxiliar para dar nombres distintos a las imágenes, por lo que la prueba no reproduce literalmente cada comando del README.
- La revisión humana sigue pendiente. El clon no incluye las mejoras locales del README posteriores a `e6636a5`; algunas dependencias transitivas variaron respecto al entorno anterior.

## 2026-12-18 — Comprobación desde clon del repositorio remoto

- Se clonó `main` remoto en la carpeta temporal `examia_revision_2cd775350c`, commit `e6636a5`, con árbol inicialmente limpio. Las mejoras locales posteriores del README no están en esa versión remota.
- Se reconstruyeron las dos imágenes con nombres exclusivos y una composición temporal propia; ambos servicios estuvieron sanos y los 15 escenarios ficticios pasaron. Evidencia: `docs/evidencias/revision_limpia_01.jsonl`. Se detuvieron los servicios y la red de la prueba.
- El cliente HTTP de esta primera corrida usó el entorno Python original mientras se preparaba uno limpio en el clon; por ello no debe presentarse ese resultado como una verificación completa de la instalación Python aislada. No sustituye la revisión por un par ni la autorrevisión diferida.

## 2026-12-18 — Preparación de la revisión cruzada

- Se volvió a consultar la actividad oficial del bloque 38. La revisión requiere un par o, si no está disponible, autorrevisión diferida al menos un día, en una terminal nueva y desde un clon limpio siguiendo el README. No se ha realizado ninguna de las dos.
- Se verificó que los archivos esenciales del despliegue estén versionados en el commit local actual. Se ampliaron las instrucciones del README y se prepararon los seis criterios VC-1 a VC-6 como pendientes en `docs/verificacion_cruzada.md`; no se asignaron resultados ni se simuló una revisión humana.

## 2026-12-18 — Repetición con código confirmado

- Se confirmó el código de los bloques 38–41 en el commit local `9bb8400` y se repitieron los 15 escenarios de la composición: 15 aprobados, con componentes simulados y sin Gemini. Evidencias: `docs/evidencias/integral_commit_01.jsonl` y `docs/registro_integral_commit.md`. El generador no detectó cambios en las rutas de código que revisa.
- Se conservaron la primera ejecución con cambios sin confirmar, sus fallos y las dos iteraciones. Falta reproducción desde clon limpio y revisión cruzada; la ejecución no supone aprobación académica ni aptitud para datos reales.

## 2026-12-18 — Ejecución integral autorizada de los bloques 38–41

- La usuaria autorizó ejecutar la composición con datos ficticios. La primera corrida completó 12/12. Se añadieron tres controles: la línea de base ampliada fue 13/15 y sus fallos se conservaron en `docs/evidencias/integral_base_02.jsonl`.
- Para la pregunta cuantitativa se escribió una prueba parcial que falló, se añadió una abstención conservadora y se obtuvo 14/15. Para la variante «rechazo» se escribió otra prueba que falló, se añadió el término y se obtuvo 15/15. La repetición tuvo resultados estructurados idénticos, con evidencias separadas y sin llamadas a Gemini.
- La suite completa posterior obtuvo 155 pruebas aprobadas y 8 advertencias. Los contenedores temporales y redes se detuvieron. `docs/registro_ejecucion_integral.md` señala que el código no estaba confirmado y describe las imágenes; falta comprobar una ejecución frente a un commit identificable y completar revisión cruzada. El modo simulado no valida hechos ni cálculos reales.

## 2026-12-18 — Defectos aislados del bloque 39

- `verificar_defectos.py` modificó copias temporales, una a la vez, y ejecutó la prueba parcial correspondiente. Cuatro defectos fueron detectados: pérdida de fuente, respuesta sin fuente, cambio del nombre del modo y fin incorrecto del mes bisiesto. El código original no se modificó. La prueba no cubre todas las piezas ni sustituye la ejecución integral.

## 2026-12-18 — Preparación de los bloques 38–41

- Se consultaron las 12 páginas y se documentó la discrepancia del índice de 23530 en `docs/course_review_38_41.md`. Se prepararon API e interfaz en Compose; el modo de práctica es explícito, emplea corpus ficticio y no activa automáticamente un respaldo ante fallos del modo real. Se pasa un archivo Compose vacío y explícito para evitar leer `.env`.
- La composición pasó `config --quiet` y sus dos imágenes se construyeron localmente. Las 23 pruebas parciales y de API pasaron con una advertencia; se comprobó la sintaxis de los nuevos scripts y que los 12 identificadores de escenarios son únicos. No se inició el stack ni se ejecutaron escenarios completos.
- Se prepararon plan de pruebas, tabla de escenarios, bitácora, verificador de stack, generador de registro y plantilla de revisión cruzada. En ese momento la prueba de defectos estaba pendiente; su resultado posterior figura arriba. Siguen pendientes la revisión por un par o autorrevisión diferida, línea de base, iteraciones medidas, ejecución integral y verificación final. No se presentaron simulaciones como uso de Gemini ni se inventaron resultados.

## 2026-12-18 — Prueba final del bloque 37

- Con autorización de la usuaria se ejecutó `verificar_imagen.py examia:0.1`: seis comprobaciones aprobadas, incluidos salud HTTP, usuario no root, dos rutas sin `.env` ni `.git`, 12 casos HTTP y estado `healthy`. No se llamó a Gemini. El contenedor temporal se detuvo y no quedó otro con su prefijo.
- La evidencia está en `docs/registro_bloque_37.md`. La comprobación de archivos no cubre toda la imagen; no se probó una consulta RAG exitosa dentro del contenedor ni se garantiza una reconstrucción idéntica. La imagen no fue publicada.

## 2026-12-18 — Construcción local de imagen del bloque 37

- La usuaria informó que Docker 29.7.2 y su motor respondían en su terminal. Con acceso autorizado se encontró el ejecutable en el directorio local de Docker Desktop, fuera de la ruta habitual revisada inicialmente.
- Se ejecutó `docker build -t examia:0.1 .` y terminó con código 0. La instalación de dependencias en la imagen emitió el aviso de pip por ejecutarse como root durante la construcción; el Dockerfile declara UID 10001 para la ejecución, que todavía no se ha verificado en un contenedor.
- La imagen quedó construida localmente. No se ejecutó el contenedor ni se probó su salud, HTTP, usuario o contenido; la prueba final requiere la aprobación de la usuaria. La construcción no fija todas las dependencias transitivas y no acredita reproducibilidad exacta.

## 2026-12-18 — Bloque 37: preparación de imagen

- Se revisaron las páginas oficiales [23518](https://learning-pro.skillnest.com/mod/page/view.php?id=23518), [23519](https://learning-pro.skillnest.com/mod/page/view.php?id=23519) y [23520](https://learning-pro.skillnest.com/mod/page/view.php?id=23520). La actividad pide Dockerfile, exclusiones, construcción y ejecución reales, más verificaciones estáticas y del contenedor. Abrir las páginas puede actualizar su visualización; no se entregó ninguna actividad.
- Se añadieron `Dockerfile`, `.dockerignore`, `requirements-container.txt`, `verificar_dockerfile.py` y `verificar_imagen.py`. Se mantienen las dependencias locales previas; el archivo específico de imagen contiene solo dependencias directas del servicio. La imagen se plantea sin root, con healthcheck y sin copiar evidencias o credenciales.
- El verificador estático pasó 7 de 7 reglas orientativas y se comprobó la sintaxis del verificador de imagen. Docker no se encontró en PATH ni en la ruta habitual de Docker Desktop; no se instaló Docker ni se construyó o ejecutó ninguna imagen. Falta una prueba real del contenedor y el verificador de imagen no ha sido probado en ejecución.
- El tag base `python:3.14-slim` es mutable y las dependencias transitivas no están bloqueadas. La comprobación de secretos del verificador de imagen revisa solo dos rutas conocidas; ninguna de estas comprobaciones demuestra seguridad general. RAG requiere montaje y configuración externos que aún no se han ensayado.

## 2026-12-18 — Pruebas finales autorizadas de los bloques 33–36

- La usuaria autorizó las pruebas finales locales con datos ficticios. La suite completa obtuvo 145 pruebas aprobadas y 8 advertencias de depreciación de dependencias; no se llamó a Gemini.
- Se inició Uvicorn temporalmente en `127.0.0.1` con puerto disponible y se detuvo al terminar. Los 12 casos compartidos pasaron mediante cliente HTTP real (4 válidos y 8 inválidos, con 404, 405 y 422); evidencia generada sin sobrescritura en `docs/registro_pruebas.md`.
- La tabla HTTP externa no incluye una consulta RAG exitosa; el caso exitoso del endpoint en pytest usa un sustituto programado. No se verificaron por estas pruebas Gemini a través de la API, instalación limpia, verificadores de ficha ni controles de producción. Horas disponibles y costo actual siguen sin confirmar.

## 2026-12-18 — Desarrollo de los bloques 33–36

- Se consultaron las 12 páginas oficiales y se registró el contraste en `docs/course_review_33_36.md`. Se creó la ficha, un diagrama de arquitectura y una autorrevisión técnica; las horas disponibles y el costo de la situación actual siguen sin confirmarse, y no se simuló una revisión por un par.
- Se instaló FastAPI 0.143.0 y se declararon FastAPI, Uvicorn 0.58.0 y httpx2 2.18.1. `pip check` informó que no hay conflictos. El entorno usa versiones de Uvicorn, Pydantic y httpx2 distintas de las propuestas en el ejemplo docente; falta verificación limpia final.
- Se implementaron endpoints locales para salud, reglas, períodos y consulta RAG configurada explícitamente. Las reglas y períodos usan funciones existentes; RAG necesita índice ficticio, selección de prompt y credencial en entorno. No se inició un servidor externo ni se llamó a Gemini en este desarrollo.
- Se prepararon una tabla compartida, pruebas internas, cliente externo y registro que no sobrescribe evidencias. Pruebas de desarrollo internas: 15 aprobadas con una advertencia de depreciación. Las pruebas finales con servidor real y su registro esperan aprobación de la usuaria. El servicio carece de autenticación y no está destinado a datos reales ni exposición pública.
- El entorno no tenía Pillow para generar el diagrama; se creó el PNG con System.Drawing. La actividad de presupuesto con horas reales y los verificadores académicos no se han ejecutado. El contenedor pertenece a una unidad posterior y no existe todavía.

## 2026-12-18 — Actualización incremental del índice

- Se añadió `update_index`: compara identificadores, contenido y metadatos; actualiza o añade fragmentos modificados, retira los ausentes y conserva sin recalcular los idénticos. Una marca persistente impide abrir normalmente el índice si la actualización falla; se puede reintentar. Las pruebas usan índices temporales y no modifican evidencias previas.
- Resultado: 13 pruebas de RAG aprobadas y una advertencia de Chroma, con embeddings simulados. Se comprobaron alta, modificación, eliminación, reapertura, repetición sin cambios y recuperación tras fallo. No se ha probado con proveedor real. Se requiere el mismo modelo de embeddings y un único escritor: no se verifican automáticamente ni hay bloqueo concurrente. No usar con datos reales.
- La suite completa posterior obtuvo 130 pruebas aprobadas y 7 advertencias de depreciación.

## 2026-12-18 — Revisión de registros y salidas del Gate 2

- Se revisaron los eventos `examia.rag`, el resultado devuelto, el JSONL del ensayo, la persistencia Chroma y la revisión de prompt. Se documentaron los destinos con contenido y los límites de la revisión en `docs/gate2_review.md`. Los JSONL y el índice son solo para el corpus ficticio; la huella de una fuente no garantiza anonimización.
- Con datos ficticios se comprobaron los eventos propios para respuesta normal, cita inválida, contexto sospechoso y excepción. Resultado: 15 pruebas de observabilidad y Gate 2 aprobadas, una advertencia de Chroma. No se verificaron registros de proveedores o dependencias, consola de excepciones, controles de acceso, cifrado ni retención. No se afirma seguridad para datos reales.

## 2026-12-18 — Ensayo real con validación de citas

- La usuaria ejecutó ocho consultas con Gemini reutilizando el índice y la selección revisada; evidencia `docs/evidencias/gate2_trial_02.jsonl`. Todas terminaron y mencionaron fuentes recuperadas; las afirmaciones principales concuerdan con los documentos revisados. La salvaguarda de liberación se aplicó al caso correspondiente. Se recuperaron todos los fragmentos etiquetados relevantes en esta muestra.
- Las respuestas reales no probaron el rechazo de fuentes inválidas; esa rama se verificó con simulaciones. La comprobación de nombres no demuestra respaldo semántico general ni registra el costo total de embeddings. La evidencia contiene preguntas y respuestas ficticias.

## 2026-12-18 — Validación de referencias del Gate 2

- Se exige que la respuesta mostrada cite al menos un archivo `.txt` recuperado y que las referencias `.txt` detectadas pertenezcan a los documentos recuperados; ante un fallo se solicita revisión humana y se descarta la respuesta original de ese resultado. Esto verifica nombres, no el respaldo semántico de cada afirmación; otros formatos pueden rechazarse. La respuesta original de la salvaguarda de liberación continúa como dato de diagnóstico, por lo que no debe mostrarse directamente sin revisión.
- La primera suite tuvo 3 fallos porque los modelos simulados de observabilidad no citaban. Se ajustaron esas muestras y la suite obtuvo 123 pruebas aprobadas y 7 advertencias conocidas. Después se amplió el caso de rutas ajenas: 15 pruebas RAG/Gate 2 aprobadas y una advertencia. Falta ensayo real tras el cambio.

## 2026-12-18 — Ensayo real integrado del Gate 2

- La usuaria ejecutó la revisión interactiva del prompt v2 y el ensayo con Gemini, con corpus ficticio. El primer intento escribió `aprobar` en minúsculas y fue rechazado porque la interfaz exige `APROBAR`; posteriormente se creó la selección y el ensayo terminó.
- Evidencias: `docs/evidencias/gate2_prompt_01.json` y `docs/evidencias/gate2_trial_01.jsonl`. Ocho consultas terminaron sin excepciones, citaron fuentes recuperadas y sus afirmaciones principales concuerdan con los documentos revisados. La salvaguarda de liberación se activó en un caso. Todos los fragmentos etiquetados relevantes se recuperaron en esta pequeña muestra.
- Siguen pendientes la comprobación en instalación limpia, la validación general de citas y las demás brechas de `docs/gate2_review.md`. El ensayo guarda preguntas y respuestas ficticias y no mide el costo total de embeddings.

## 2026-12-18 — Gate 2: preparación del ensayo integrado

- Se repitió el autochequeo local: 4 pruebas aprobadas y una advertencia de depreciación de Chroma. El entorno aislado no pudo iniciar Python por permisos; la ejecución con acceso autorizado sí funcionó.
- La sesión del asistente no dispone de una credencial de Gemini. El ensayo real queda pendiente de la ejecución interactiva por la usuaria: primero debe revisar el prompt y después ejecutar el ensayo con corpus ficticio. No se han consultado ni guardado credenciales.

## 2026-12-18 — Revisión inicial del Gate 2

- Se revisaron las tres páginas de la unidad Gate 2: 20481, 20482 y 20483. La rúbrica exige seis dimensiones con promedio mínimo de 80 % y cuatro condiciones no compensables: flujo íntegro, citas, logs sin datos sensibles y supervisión humana funcional.
- `docs/gate2_review.md` contrasta cada criterio y conserva las brechas: ejecución real del flujo actual, validación de citas, revisión de todos los destinos de logs, supervisión humana y control de producción, actualización incremental del índice y verificación limpia final.
- Se añadió `tests/test_gate2.py` usando Chroma y las funciones reales con embeddings y respuestas simulados. Resultado del autochequeo: cuatro pruebas aprobadas y una advertencia. Esto no demuestra que todas las respuestas reales citen correctamente ni acredita aprobación académica. Sin llamadas a API ni publicación de la entrega.

## 2026-12-18 — Verificación previa a revisión del Gate 2

- Por solicitud de la usuaria se prepararon para commit y push la muestra ficticia de clasificación, su evidencia, la decisión y la matriz revisadas. Se conservan fuera los índices Chroma, el archivo local `main` y el cambio previo de `.gitignore`.
- Suite ejecutada antes del commit: 115 pruebas aprobadas, siete advertencias, sin llamadas a la API. El costo total de RAG y el plazo del criterio de iteración permanecen documentados como pendientes; la usuaria autorizó no bloquear el avance por el costo.

## 2026-12-18 — Revisión de la escala de riesgos

- La usuaria consideró razonables la escala y los siete puntajes propuestos para el prototipo actual, que usa datos ficticios. La aprobación corresponde a estos valores iniciales, no a la puesta en producción ni al uso de datos reales.
- Se actualizó la matriz para reflejar esa decisión. Las siete filas siguen al límite de categoría y deben reevaluarse si cambia el alcance o aparece nueva evidencia. Cambio documental; no se ejecutaron pruebas ni API.

## 2026-12-18 — Plazo de revisión y escala propuesta

- La usuaria propuso un mes para comprobar y cerrar el criterio temporal del bloque 30; se registró el 18 de enero de 2027 como fecha de referencia. No se asumió que el plazo de revisión resuelva si el sistema necesita iterar en menos de un día y no se creó un recordatorio automático.
- Se añadió a `docs/ai_risk_matrix.md` una escala orientativa de probabilidad e impacto de 1 a 5, junto con la propuesta de puntajes ya existente. Son juicios iniciales para el prototipo ficticio, pendientes de revisión de la usuaria; no se interpretan como probabilidades estadísticas ni como aprobación para producción.

## 2026-12-18 — Muestra real de clasificación y respuestas del método

- La usuaria indicó que las reglas, una vez definidas, no suelen cambiar fácilmente; que no hay límites de intentos por ahora; que el plazo de iteración aún no está definido; y que no se necesitan variantes distintas por centro.
- La usuaria ejecutó la muestra de 20 consultas ficticias. Se revisó la traza `docs/evidencias/clasificador_20_01.jsonl`: 0/20 salidas con formato inválido y 20/20 categorías coincidentes. El nombre del modelo no se guardó en el archivo. La muestra mide solo esos casos y no evalúa tono, generalización ni un modelo ajustado.
- Se incorporó un resumen que recalcula los resultados desde las salidas y valida que los 20 casos correspondan a la muestra. Con las respuestas disponibles quedan dos escenarios posibles para el método, documentados en `docs/personalization_decision.md`; no se inventó una respuesta al plazo. Suite: 115 pruebas aprobadas y siete advertencias, sin nuevas llamadas a API durante la verificación local. Tras esa suite se añadió el modelo a los registros futuros y las tres pruebas de la muestra volvieron a pasar; la traza anterior se conservó sin modificar.

## 2026-12-17 — Muestra de formato para el bloque 30

- La usuaria indicó que de momento no hay límites de entrenamiento. La pregunta del curso combina ese aspecto con la necesidad de iterar en menos de un día, que sigue sin confirmar; no se asignó un booleano sin ambas piezas. También señaló que los casos deben revisarse uno por uno; queda por aclarar si se requieren variantes del comportamiento del sistema por centro u otro criterio.
- Se prepararon 20 consultas ficticias, distintas de los 16 ejemplos de práctica, en `src/classifier_evaluation.py`. El ensayo puede registrar salidas de Gemini y distinguir formato JSON de acierto de tema; usarlo implica 20 llamadas reales y requiere la credencial en el entorno. No se han generado respuestas reales para esta muestra.
- Se verificaron localmente equilibrio, ausencia de duplicados entre conjuntos y comportamiento de validación. Suite: 114 pruebas aprobadas y siete advertencias. No se usaron datos reales ni se llamó a API para estas pruebas.

## 2026-12-17 — Ajustes tras contrastar las consignas 30–32

- Bloque 30: se implementaron puntuación, empates y sensibilidad del método. Con 16 ejemplos de práctica, el criterio de 200 ejemplos es falso; cuatro respuestas permanecen desconocidas. Se exploraron 16 escenarios hipotéticos sin presentarlos como hechos ni adjudicar una ganadora definitiva.
- Bloque 31: se añadieron `contextvars`, fecha y nivel, conteos de recuperación, motivos y huella de fuente de fragmentos sospechosos, tokens totales y huella del mensaje de sistema. Una sospecha detiene la respuesta y exige revisión humana; se delimita el contexto en el prompt. Las huellas no anonimizan nombres predecibles y el filtro sigue siendo limitado.
- Bloque 32: se añadieron puntajes y sensibilidad para siete riesgos, con supervisión concreta, y metadatos y comparación de dos versiones reales del mensaje de sistema. Los valores de riesgo son estimaciones provisionales, todas al límite de categoría, y requieren revisión humana. El archivo de selección de prompt sigue siendo falsificable y no constituye un control seguro de producción.
- Verificación: 112 pruebas locales aprobadas, siete advertencias. No se llamó a API ni se instalaron paquetes; el contenido cambió respecto de los ensayos reales anteriores y necesita nueva evaluación si se pretende demostrar su comportamiento con Gemini.

## 2026-12-17 — Contraste completo de contenidos 30–32

- Tras cerrar el índice lateral se accedió al contenido principal de las nueve páginas del índice: 20470–20472 y 20474–20479, incluidos los ejemplos de las actividades. `20473` mostró error y no aparece en el índice. El detalle y las brechas concretas están en `docs/course_review_30_32.md`.
- Se identificaron pendientes: método cuantitativo y sensibilidad del bloque 30; trazas, metadatos, filtro y demostraciones del bloque 31; comparación y metadatos de versiones, matriz numérica y sensibilidad del bloque 32. La revisión humana de un despliegue de producción sigue requiriendo controles que el prototipo no implementa.
- Solo se revisaron páginas y documentación para este paso; no se cambiaron código ni resultados y no se ejecutaron pruebas ni API. Abrir páginas puede actualizar automáticamente su marca de visualización.

## 2026-12-17 — Acceso a contenidos de los bloques 30–32

- A petición de la usuaria se comprobó el índice del curso: identifica nueve páginas, 20470–20472 y 20474–20479, tres por bloque. Al abrir `mod/page/view.php?id=20473`, Skillnest mostró una página de error; ese identificador no figura como página de estos bloques en el índice.
- Se abrieron las páginas 20470, 20471, 20474, 20475, 20476, 20477 y 20478, además de las actividades 20472 y 20479 previamente abiertas. Se visualizaron parcialmente 20474, 20475 y 20478; el conector no devolvió su contenido principal completo mientras el índice lateral estaba abierto. Abrirlas puede actualizar automáticamente el progreso de visualización. No se envió ninguna entrega.
- La revisión completa y el contraste de las nueve páginas siguen pendientes. Se solicitó cerrar el índice lateral para permitir al conector leer el contenido; no se afirma que abrir o visualizar una página equivalga a revisarla íntegramente.

## 2026-12-17 — Selección requerida en el flujo RAG local

- `answer_question` y `rag_trial` exigen ahora una selección de prompt con versión y huella válidas antes de recuperar documentos o consultar un modelo. Una prueba verifica que la ausencia o el rechazo impiden la recuperación; la selección se valida también antes de iniciar el ensayo real.
- Suite local: 105 pruebas aprobadas y siete advertencias. El archivo de selección puede fabricarse fuera del grafo y no autentica a quien decide; el mecanismo no es un control de seguridad o despliegue de producción. No hubo nuevas llamadas a la API.

## 2026-12-17 — Selección local de prompt revisado

- Se amplió el ejercicio del bloque 32: una aprobación explícita puede crear un archivo nuevo con versión y huella; el rechazo no lo crea, y el flujo RAG puede cargarlo verificando la huella. Las pruebas cubren rechazo, aprobación y modificación de la huella.
- Limitación: la selección es opcional, el flujo predeterminado usa `v2` sin ella, y el archivo no autentica a quien aprobó. No es una puerta obligatoria de producción ni un despliegue real. Suite: 104 pruebas aprobadas y siete advertencias; no se llamó a API.

## 2026-12-17 — Bloque 32: matriz y revisión de versiones

- La parte visible de la actividad pide al menos dos versiones del prompt, un punto de supervisión humana para desplegar una versión y una matriz con al menos cinco riesgos. Se documentaron siete riesgos, sus controles y brechas; se registraron las versiones anterior y actual del prompt real con huellas SHA-256.
- Se creó un grafo local con `interrupt` y una demostración interactiva de aprobación o rechazo. Las pruebas simulan decisiones y confirman que el grafo se detiene hasta recibirlas. Limitación importante: no se activa ni despliega ninguna versión, ni se autentica la decisión o persiste una auditoría; por tanto el punto de supervisión de un despliegue real no está implementado. La consigna completa aún no pudo obtenerse mediante el conector.
- `langgraph==1.3.1` ya estaba instalado y se declaró explícitamente como dependencia directa. `pip check` no detectó conflictos. No hubo API ni datos reales; falta verificar instalación limpia posterior a esta declaración.

## 2026-12-17 — Bloque 31: trazabilidad y filtro de contexto

- Se consultó la parte visible de la actividad: registro estructurado con `trace_id`, consumo y filtro de inyección sobre el contexto antes del prompt. Se implementaron eventos sin contenido de usuario, registro de tokens de generación cuando están disponibles y filtro heurístico con rechazo de contexto sospechoso.
- La prueba local verifica trazas, errores sin contenido, eventos JSON y que un patrón de inyección no llegue al modelo. Si no queda contexto, no se invoca el modelo. El filtro no cubre todos los ataques ni reemplaza controles de seguridad. El destino del registro se configura explícitamente; los embeddings y el costo total no están medidos.
- La consigna completa todavía no pudo obtenerse mediante el conector. No hubo ejecución real ni se usaron datos reales. Suite: 101 pruebas aprobadas y siete advertencias; incluye los cambios locales en preparación del bloque 32.

## 2026-12-17 — Bloque 30: decisión de personalización

- Se consultó la actividad visible de Skillnest: pide fundamentar una técnica de personalización para el proyecto y considerar costos de datos, infraestructura y tiempo. `docs/personalization_decision.md` compara RAG, fine-tuning, PEFT y soft-prompting y propone RAG con revisión humana y reglas explícitas, citando la evidencia y el error observado.
- No se estimaron cifras sin evidencia ni se entrenó un modelo. La decisión es provisional y las preguntas cuantitativas sin datos quedan sin responder; la lectura de la consigna completa sigue limitada por el conector.

## 2026-12-17 — Bloque 29: dataset de personalización

- La usuaria autorizó continuar al bloque 29 y decidió no bloquear el avance por el costo total de RAG desconocido. La actividad visible solicita un dataset propio de al menos 10 ejemplos, balance, validación y comprobar que el validador detecta datos rotos; la preparación no requiere enviar entrenamiento.
- `src/dataset_tuning.py` prepara 16 ejemplos ficticios en cuatro categorías equilibradas para clasificar el tema de una consulta, sin decidir reglas financieras. La ejecución local informó 16 ejemplos, cuatro por categoría y cero problemas; las pruebas incluyen JSON inválido, duplicados, esquema y tipo incorrectos.
- `google-genai==3.9.0` ya estaba instalado como dependencia transitiva y se declaró explícitamente. `pip check` no encontró conflictos. Suite local: 93 pruebas aprobadas y siete advertencias. No se llamó a API, no se envió un trabajo de tuning ni se evaluó generalización. La nueva declaración directa aún no se ha probado en una instalación limpia posterior al cambio.

## 2026-12-17 — Pruebas en copia y entorno nuevos

- La usuaria informó que, siguiendo el procedimiento de clonación e instalación limpia en Windows con Git Bash, la suite terminó con `91 passed, 7 warnings in 8.73s`.
- La usuaria confirmó `Python 3.14.7` y `No broken requirements found.` como salida de `pip check`. Evidencia: salidas compartidas en la conversación. Las pruebas son locales y simuladas, sin llamadas a Gemini; la comprobación se realizó en una copia nueva del mismo equipo.

## 2026-12-17 — Revisión documental antes del cierre

- Se contrastaron el README, el registro, el plan y la evidencia real. Se añadió al comienzo de `docs/work_plan.md` un estado actual para distinguirlo de las decisiones históricas. La réplica del bloque 25 está ejecutada, el costo total de RAG permanece desconocido y la instalación limpia de las dependencias actuales está pendiente.
- El índice Chroma de práctica y la réplica no se incluirán en el commit. La salida de `git diff --check` no mostró errores de espacios; no se modificó el código ni se ejecutaron nuevas pruebas durante esta revisión documental.

## 2026-12-17 — Revisión de costo del ensayo RAG

- Se revisó la evidencia `rag_trial_02.jsonl`: ocho consultas registraron 2.941 tokens de entrada y 649 de salida en generación. Con tarifas de pago estándar publicadas de USD 0,25 y USD 1,50 por millón respectivamente, la estimación parcial es USD 0,00170875. No acredita la modalidad de facturación ni el cargo efectivo.
- `docs/rag_cost_review.md` documenta fuente, fórmula, tiempos y límites. Los tokens de embeddings no se registraron; no se puede reconstruir el costo total, ni se asumió cero. No hubo nuevas llamadas a Gemini ni se modificaron las evidencias.

## 2026-12-17 — Réplica guiada del bloque 25

- Se consultó la actividad completa: solicita cinco textos ficticios de una tienda, fragmentación de tamaño 150 y solapamiento 20, indexación con embeddings reales y reapertura de Chroma. Indica expresamente que el ejercicio no se entrega ni se commitea.
- Se preparó la réplica en una carpeta temporal fuera del repositorio. Comprobación local sin API: cinco fragmentos, ninguno vacío, sin duplicados y 490 caracteres tanto en los fragmentos como en el corpus, coincidiendo con la actividad. La réplica usa una variable de entorno y no lee archivos de credenciales.
- La usuaria ejecutó la fase real desde su terminal y compartió la salida: cinco fragmentos, 490 caracteres y cinco elementos tras reabrir el índice Chroma. Coincide con los resultados esperados en la actividad. El índice de práctica está separado del índice de Examia y la réplica no se incluirá en commits. La evidencia de esta ejecución es la salida compartida en la conversación; no se generó un registro dentro del repositorio.

## 2026-12-17 — Ensayo real con corpus corregido

- La usuaria ejecutó `src.rag_trial` con un índice nuevo y los ocho casos; evidencia: `docs/evidencias/rag_trial_02.jsonl`. Se revisaron las respuestas y fuentes. En el caso de liberación, tanto la respuesta original del modelo como la respuesta mostrada distinguen la regla de cobro y pago del orden entre firma y liberación. En el resultado mostrado se aplicó la salvaguarda explícita (`guard_applied=true`).
- Con las etiquetas actuales y `k=3`, precisión media 0,375 y recall medio 1,0; tiempo de indexación 2,04 s y tiempo total medio por consulta 1,63 s. El corpus corregido cambió la fragmentación, por lo que la comparación con la corrida anterior tiene esa limitación. Las métricas corresponden a ocho preguntas, no a una garantía general de corrección.
- No se registraron tokens de embeddings ni tarifas; el costo total sigue siendo desconocido. La salvaguarda solo cubre coincidencias textuales de «liberaci» y las respuestas siguen requiriendo revisión humana. La réplica guiada del bloque 25, la revisión académica y la instalación limpia siguen pendientes.

## 2026-12-17 — Corrección de la fuente ambigua

- Se identificó que el propio corpus decía que no era necesario esperar la liberación «para cumplir este requisito», lo que podía asociar la liberación con la firma. Se corrigió `02_firma.txt` para aclarar que no es necesario esperar la liberación para cobrar al centro o pagar al médico, y que no hay una regla confirmada sobre el orden de firma y liberación.
- Un índice nuevo incorpora una huella del corpus y del esquema de fragmentación; el ensayo rechaza índices antiguos o que ya no correspondan al contenido actual. No se borró ni modificó el índice anterior. La salvaguarda exige recuperar el fragmento concreto que contiene la regla, no cualquier fragmento del mismo archivo.
- Suite local: 91 pruebas aprobadas y siete advertencias, incluidas comprobaciones de índice desactualizado y ausencia del fragmento pertinente. La prueba real con un índice nuevo quedó solicitada. Las dos respuestas anteriores se conservan como evidencia del error y no prueban el comportamiento del corpus corregido.

## 2026-12-17 — Salvaguarda para consultas de liberación

- Tras el error persistente en dos respuestas reales, se incorporó una regla explícita para preguntas que contengan «liberaci»: si se recupera `02_firma.txt`, la respuesta mostrada explica la condición confirmada para cobro y pago y aclara que la fuente no define el orden de firma y liberación; si no se recupera, pide revisión humana. La traza conserva `model_answer` y `guard_applied` para no ocultar la respuesta original.
- La coincidencia textual es limitada y no garantiza cubrir todas las formulaciones ni validar cualquier respuesta RAG. Suite local: 90 pruebas aprobadas y siete advertencias. La verificación real de la salvaguarda quedó solicitada a la usuaria; la réplica guiada del bloque 25 y el costo total del RAG siguen pendientes.

## 2026-12-17 — Ejecución real RAG y error persistente

- La usuaria ejecutó el ensayo autorizado con `gemini-embedding-001` y `gemini-3.1-flash-lite`. La evidencia `docs/evidencias/rag_trial_01.jsonl` contiene indexación y ocho casos; media de precisión por fragmento 0,375, recall 1,0, tiempo de indexación 1,54 s y tiempo total medio por consulta 4,91 s. Etiquetas y corpus son pequeños; las métricas no garantizan respuestas correctas. No se registraron tokens de embeddings ni tarifas, por lo que el costo total es desconocido.
- Revisión humana: en «¿Hay que esperar la liberación?» el modelo sostuvo que no hacía falta esperar para firmar, una relación no confirmada. Se ajustó el prompt para aclarar la regla y se repitió el caso reutilizando el índice. La evidencia `rag_trial_caso_02.jsonl` aún vincula de manera ambigua la liberación con cumplir el requisito de firma. Error persistente; no se considera corregido ni se alteraron las evidencias.
- La suite posterior al ajuste tuvo 89 pruebas aprobadas y siete advertencias. Falta resolver y volver a evaluar el caso, ejecutar la réplica guiada del bloque 25, contrastar criterios restantes y verificar instalación limpia. No se declara cerrado el conjunto de bloques.

## 2026-12-17 — Verificación adicional para cerrar RAG

- Nueva ejecución local: 89 pruebas aprobadas y siete advertencias de obsolescencia. El ensayo real RAG aún no estaba disponible al comprobar la carpeta de evidencias; se pidió a la usuaria ejecutarlo desde su terminal configurada.
- La página del bloque 25 indica que la réplica guiada usa un corpus de ejemplo y no debe entregarse ni commitearse. La réplica todavía no se ha ejecutado y el índice del proyecto no la reemplaza.
- El ensayo permite ahora introducir opcionalmente tarifas de entrada y salida para estimar únicamente el costo de generación. Sin conteos de embeddings, el costo total sigue siendo desconocido. No se consultaron tarifas ni se atribuyeron costos reales.

## 2026-12-17 — Desarrollo RAG para bloques 24–28

- La usuaria autorizó avanzar hasta el bloque 28, incluidas las dependencias y verificaciones de esas unidades. Se instalaron y declararon `langchain-chroma==1.2.0`, `chromadb==1.5.9` y `langchain-text-splitters==1.2.0`. La instalación actualizó dependencias transitivas, entre ellas Pydantic. `pip check` no detectó conflictos; falta validar instalación limpia.
- Se implementó creación y reapertura de Chroma sin reemplazar índices existentes, identificadores de fragmentos, recuperación con fuentes y prompt, métricas de precisión y recall, medición de tiempos y un ensayo con ocho preguntas etiquetadas antes de la recuperación. El costo total permanece desconocido sin datos y tarifas suficientes. La evaluación es por fragmento y no mide corrección de respuesta ni citas.
- Verificación local: 89 pruebas aprobadas y siete advertencias de obsolescencia; la persistencia de Chroma se comprobó con embeddings simulados y rutas temporales. Una prueba verifica que las etiquetas correspondan a fragmentos existentes. No se ha ejecutado todavía el ensayo RAG real. La credencial no está en el entorno del asistente; se solicitó a la usuaria ejecutar el ensayo desde su terminal configurada, sin compartir la clave.
- El conector de Skillnest falló intermitentemente al obtener contenido completo. Se revisaron partes visibles: bloque 27 solicita entre ocho y quince preguntas con identificadores etiquetados y bloque 28 solicita métricas reales de tiempo y tokens del flujo completo. No se afirma cumplimiento completo hasta revisar los resultados y las consignas restantes.

## 2026-12-17 — Actualización del README

- Se actualizó `README.md` para describir el agente y su ensayo real, memoria, límites de autonomía y avance parcial de RAG. También se aclaró que la instalación limpia histórica no cubre las dependencias actuales y que la suite más reciente registrada tuvo 85 pruebas aprobadas.
- Revisión documental contra código, evidencia y registro de trabajo. No se ejecutaron nuevas pruebas ni llamadas a API para esta edición.

## 2026-12-17 — Inicio de RAG, bloques 24–26

- Se consultaron parcialmente las actividades de Skillnest: el bloque 24 solicita al menos cinco documentos, embeddings y persistencia en Chroma; el 26 solicita recuperación semántica real y un prompt con fuentes. La actividad 25 aún requiere revisión completa. Al abrir páginas Skillnest puede marcar su visualización; no se enviaron entregas.
- Se creó `docs/rag_corpus/` con cinco documentos de práctica basados en el contexto y reglas confirmadas o pendientes de Examia, `src/rag_corpus.py` para cargarlos y fragmentarlos conservando fuentes, y `src/rag_prompt.py` para preparar contexto y un prompt con citas. No existe todavía búsqueda semántica ni garantía de citas correctas.
- Verificación local: 85 pruebas aprobadas, seis advertencias de obsolescencia previas. Se comprobó que `langchain_chroma` y `chromadb` no están instalados, y que `langchain_text_splitters` sí. No se instaló nada ni se consumió API; instalación, indexación real y lectura completa de las actividades permanecen pendientes.

## 2026-12-17 — Ensayo real del agente clásico

- La usuaria ejecutó el ensayo autorizado con `gemini-3.1-flash-lite`. La traza `docs/evidencias/ensayo_gemini_2.jsonl` registra cinco casos con datos ficticios. El intento anterior fallido se conserva por separado.
- Revisión manual: la consulta del período llamó a `get_monthly_period` para febrero de 2024 y obtuvo el día 29; la consulta de firma llamó a `get_exam_rule` con `signature` y recogió la condición de firma y la excepción de liberación. En la misma sesión el segundo turno recordó «Centro Azul»; otra sesión no lo mencionó e indicó no conocer el contexto anterior. Son observaciones de una sola ejecución, no una garantía general.
- La respuesta sobre firma empleó «proceder con este trámite»; debe revisarse para evitar interpretarla como autorización de ejecutar pagos o cobros. El agente no tiene herramientas para realizarlos. Se mantienen las advertencias de obsolescencia de las clases de memoria.

## 2026-12-17 — Error real de memoria y corrección local

- La usuaria ejecutó el ensayo autorizado con Gemini. El intento falló al procesar la respuesta estructurada del modelo en la memoria: el formato de bloques de texto se interpretó como una lista de mensajes. El archivo `docs/evidencias/ensayo_gemini.jsonl` quedó vacío; no demuestra un ensayo completo. La salida evidencia al menos una respuesta del modelo, pero no permite afirmar qué casos anteriores tuvieron éxito.
- Se adaptó el agente para convertir los bloques de texto de salida antes de guardar el historial, conservando los pasos intermedios. Se añadió una prueba con respuesta estructurada y un segundo turno.
- Suite local: 81 pruebas aprobadas, seis advertencias de obsolescencia. La corrección aún no se ha probado con Gemini; se debe usar un nombre nuevo de archivo para no sobrescribir la evidencia del intento fallido.

## 2026-12-17 — Preparación del ensayo con Gemini

- La usuaria autorizó consumir API con datos ficticios. La comprobación de presencia de variables de credencial en el entorno del proceso devolvió falso, sin mostrar valores ni leer archivos de secretos; no se efectuaron llamadas.
- `src/exam_classic_trial.py` prepara cinco turnos ficticios para observar herramientas, continuidad y aislamiento. La salida JSONL requiere un nombre de archivo nuevo; si el ensayo falla después de crearlo, el archivo puede quedar vacío y no constituye evidencia de éxito. La revisión de la traza debe ser humana.
- Suite local: 80 pruebas aprobadas, cinco advertencias de obsolescencia. El ensayo fue probado con respuestas simuladas; sigue pendiente una ejecución con Gemini en un entorno que tenga su credencial configurada y un modelo habilitado.

## 2026-12-17 — Agente con interfaz clásica

- Con autorización de la usuaria se instaló y declaró `langchain-classic==1.1.0` (pip instaló además las dependencias transitivas `langchain-text-splitters` y `sqlalchemy`). Se creó `src/exam_classic_agent.py` con `AgentExecutor`, pasos intermedios y `RunnableWithMessageHistory` por sesión.
- La suite registró 79 pruebas aprobadas y cinco advertencias de obsolescencia; `pip check` no detectó conflictos. Las pruebas usan respuestas programadas y verifican ambas herramientas, respuesta sin herramienta y aislamiento de historiales; no prueban selección autónoma de un modelo real.
- La biblioteca marca `RunnableWithMessageHistory` e `InMemoryChatMessageHistory` como obsoletos; se utilizan para seguir la actividad. Falta una instalación limpia y la ejecución con API, sujeta a autorización separada. El agente moderno anterior y su demostración permanecen disponibles.

## 2026-12-17 — Contraste con actividades y traza ficticia

- Tras cerrar el índice lateral se revisó el contenido principal de las actividades 21, 22 y 23 y las lecciones sobre herramientas estructuradas y trazas. El bloque 21 indica expresamente `AgentExecutor`, `create_tool_calling_agent`, `return_intermediate_steps=True` y dos invocaciones reales; el prototipo actual no cumple literalmente esa interfaz. El bloque 22 muestra `RunnableWithMessageHistory` y prueba de contexto y aislamiento; el 23 pide trazas persistentes y límites respaldados por ejecuciones.
- `src/exam_agent_demo.py` reproduce dos turnos con llamadas programadas y puede crear un archivo JSONL nuevo sin sobrescribir uno existente. `docs/evidencias/exam_agent_demo_20261217.jsonl` se generó con datos ficticios: no demuestra selección autónoma ni ejecución con modelo real. Se aclararon los docstrings de las herramientas y se amplió el documento de autonomía.
- Verificación: 75 pruebas aprobadas; demostración local completada sin API. No se instalaron dependencias ni se modificaron datos reales. La instalación de `langchain-classic` y el uso de API requieren autorización.

## 2026-12-17 — Aprobación humana simulada

- Se añadió `src/approval_simulation.py`, un ejercicio aislado en memoria que exige una decisión booleana explícita antes de ejecutar una acción ficticia. El rechazo y la ausencia de decisión bloquean la ejecución; no permite repetirla ni cambiar la decisión.
- `tests/test_approval_simulation.py` verifica aprobación, rechazo, ausencia de decisión y transiciones inválidas. La suite completa finalizó con 74 pruebas aprobadas, sin API ni datos reales.
- Limitaciones: no está integrado al agente, no autentica personas y no constituye control para operaciones reales. Falta revisar las consignas completas y la ejecución con un modelo real, sujeta a autorización.

## 2026-12-17 — Dependencia del prototipo

- Tras la autorización de la usuaria se agregó `langchain==1.5.3` a `requirements.txt`, para el prototipo con `create_agent`. No se instaló ni actualizó ningún paquete.
- Verificaciones del entorno existente: `pip check` no encontró conflictos y la suite local completó 70 pruebas aprobadas. El modelo utilizado en las pruebas del agente es simulado.
- Pendientes: instalación limpia reproducible, revisión completa de consignas y aceptación académica de la alternativa a `langchain_classic`. No se ha realizado una llamada real a API.

## 2026-12-17 — Consulta parcial y prototipo local de bloques 21–23

- La sesión autenticada permitió consultar Skillnest. La actividad del bloque 21 muestra al menos dos herramientas y una base `langchain_classic`; el bloque 22 integra herramienta estructurada y memoria; la actividad core del 23 pide clasificación de riesgo, supervisión y trazas. El conector no expuso el contenido completo de las páginas: queda pendiente revisarlo y verificar todos los criterios. Abrir páginas puede actualizar automáticamente el progreso de visualización del curso; no se envió ninguna entrega.
- Se añadió `get_monthly_period` con parámetros validados y un agente experimental con `create_agent`, memoria temporal separada por sesión y dos herramientas de consulta. Se preparó `docs/agent_autonomy.md`. No hay flujo de aprobación simulada ni persistencia de trazas.
- `langchain` y `langgraph` estaban instalados, pero no declarados como dependencias directas: el prototipo no acredita instalación reproducible ni equivalencia con la interfaz clásica del curso. No se instalaron paquetes ni modificó `requirements.txt`.
- Verificación: `.\venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: 70 aprobadas, con modelo simulado y sin llamadas a API. La primera ejecución con `python` falló porque el comando no estaba disponible; el entorno virtual requirió autorización de ejecución fuera del sandbox.
- Falta probar con modelo real previa autorización, validar los criterios completos y acordar dependencias. No se acredita aprobación académica.

## 2026-12-17 — Línea base y herramienta inicial

- Objetivo: revisar hasta el Bloque 20 e iniciar una herramienta local para el Bloque 21.
- Referencia: commit `b0866a8`; `src/exam_tools.py` y `tests/test_exam_tools.py` fueron creados después y no tienen commit.
- La herramienta consulta reglas confirmadas o pendientes; las pruebas cubren temas conocidos y desconocidos.
- Verificación registrada: `python -m pytest tests -v` desde la raíz: 62 aprobadas antes de la herramienta. Después, `python -m pytest tests -q -p no:cacheprovider`: 67 aprobadas. Pruebas simuladas/locales, sin API.
- Evidencia: salida de terminal de esas ejecuciones; no se generó archivo de resultados nuevo. Las corridas reales anteriores permanecen en `docs/evidencias/`.
- Límite: todavía no existe agente. Una primera ejecución desde la carpeta contenedora falló al importar `src`; repetir desde la raíz correcta resolvió la ubicación.

## 2026-12-17 — Plan y reglas de trabajo

- Objetivo: documentar instrucciones, plan aprobado y registro verificable para los bloques 21–23.
- Archivos: `AGENTS.md`, `docs/work_plan.md` y `docs/work_log.md`, para conservar reglas, criterios y antecedentes.
- Verificación: revisión del estado Git y comprobación local de módulos: `langchain_classic` no está instalado; `langgraph` está disponible. No se instaló nada ni se consultó una API.
- Evidencia: documentación de este registro. Consigna académica pendiente; los ejemplos del profesor no acreditan aprobación académica.
- Siguiente paso: comprobar qué alternativa instalada permite construir y probar el agente sin agregar dependencias; si no es viable, documentar el bloqueo y avanzar con trabajo independiente.

## 2026-12-17 — Compatibilidad del agente

- Se comprobó mediante `importlib.util.find_spec` que `langchain_classic` no está instalado y que `langchain` y `langgraph` sí están presentes. También se inspeccionó la firma local de `langchain.agents.create_agent`.
- Limitación: `langchain` y `langgraph` no figuran como dependencias directas en `requirements.txt`. Su presencia en este entorno no garantiza una instalación reproducible. No se instaló ni actualizó ningún paquete.
- Decisión pendiente: verificar la consigna y acordar la dependencia explícita y su versión antes de incorporar un agente basado en ella. El ejemplo del profesor requiere `langchain_classic`.
- Evidencia: salida de las comprobaciones locales; no hubo consultas a modelos.

## 2026-12-17 — Propuesta de dependencia y acceso a consignas

- Objetivo: contrastar una dependencia reproducible y verificar el acceso al portal de aprendizaje.
- Archivos: `docs/work_plan.md` recoge la propuesta provisional; este registro conserva los resultados.
- Verificación local: `python -m pip show langchain langchain-core langchain-google-genai langgraph` informó versiones 1.5.3, 1.9.3, 4.6.0 y 1.3.1, respectivamente. `python -m pip check`: `No broken requirements found.` No se instaló ni actualizó ningún paquete.
- Propuesta: `langchain==1.5.3`, ya instalado, para `create_agent`; su compatibilidad funcional y una instalación limpia siguen sin verificarse. El material del profesor usa otra interfaz mediante `langchain_classic`.
- La consulta web pública del portal mostró acceso mediante inicio de sesión. No hay disponible una herramienta de navegador interactivo con acceso a la sesión personal; no se verificó una sesión autenticada ni se consultaron las consignas.
- Evidencia: salida de comandos y página pública de acceso. La validación académica y el ensayo real con API siguen pendientes; ninguna aprobación académica está acreditada.
- Siguiente paso: revisar las consignas oficiales cuando estén disponibles y decidir la interfaz y dependencia antes de implementarlas.

## 2026-12-17 — Investigación de acceso al navegador

- Objetivo: identificar una integración de navegador sin instalar ni configurar complementos.
- Se inspeccionaron las herramientas disponibles: no se expone `node_repl`, necesario para inicializar la guía local de control de Windows. Por tanto, no se comprobó una sesión personal mediante esa vía.
- La búsqueda del directorio de complementos mostró Opera Browser Connector y TinyFish como opciones disponibles pero no instaladas. Su compatibilidad efectiva con esta sesión y el portal no se ha probado.
- La carpeta `docs/course_requirements` y sus consignas no estaban disponibles en la comprobación; permanece pendiente contrastar los bloques con las consignas oficiales.
- Verificaciones: consulta de herramientas y del directorio de complementos; inspección de nombres de archivos. Sin instalación, llamadas a Gemini ni pruebas de código.
- Siguiente paso: leer las consignas cuando la usuaria las haya guardado y evaluar las decisiones de implementación y dependencias.
