> **Archivo hist?rico:** conserva el contenido del README anterior; los estados y resultados reflejan el momento en que se escribieron. Consulta el README principal para las instrucciones actuales.

# Examia — Asistente de conciliación mensual con IA

Proyecto de aprendizaje desarrollado durante la Especialización en
Inteligencia Artificial de Skillnest / Accenture 2026.

Autora: Susana Farías.

## Problema de negocio

Examia necesita revisar sus reportes mensuales de exámenes para determinar
qué corresponde cobrar a los centros médicos y pagar a los médicos informantes.

La fecha de ingreso de un examen puede ser distinta de su fecha de firma.
Además, los reportes muestran el estado del examen al momento de descargarlos.
Esto hace necesario revisar los cambios entre períodos para evitar omisiones
y cobros o pagos duplicados.

## Objetivo

Desarrollar una herramienta en Python que apoye la conciliación mensual
de exámenes y utilice IA generativa para explicar los resultados y preparar
resúmenes para revisión humana.

## Alcance actual — Gate 1 y avances M2

Esta versión implementa la base técnica de integración con Gemini y los avances del cliente modular de M2:

- Cliente de la API REST con funciones separadas y `generate_text` como interfaz de consulta de texto.
- Validación de entradas y configuración.
- Manejo de errores de conexión, tiempo de espera, HTTP y formato JSON.
- Clasificación de errores de acceso sin reintentos y de errores HTTP 429 y 500+ con reintentos.
- Espera exponencial con jitter, límite de espera y máximo de intentos.
- Mensaje de error claro al agotarse los intentos.
- Extracción del texto generado.
- Instrucciones de sistema separadas del contenido del usuario mediante `build_request`.
- Solicitud de salida JSON mediante un esquema.
- Interpretación y validación de claves y tipos de la respuesta generada.
- Banco de tres prompts con ejemplos ficticios de Examia.
- Script de consistencia y registro de sus resultados.
- Estimación parcial del costo por tokens de entrada y salida, con registro opcional y acumulado por sesión.
- Registro único de costo después del envío exitoso, fuera del mecanismo de reintento.
- Ensayo de diez consultas reales consecutivas, sin observar un HTTP 429.
- Pruebas automatizadas con simulaciones para el cliente y los componentes posteriores.
- Comparación de modelos y decisión de arquitectura documentada.
- Agente de consulta con dos herramientas, pasos intermedios y memoria temporal por sesión (bloques 21 y 22).
- Documento de límites de autonomía y simulación aislada de aprobación humana (bloque 23).
- Avance de RAG: corpus de práctica, fragmentación con fuentes y preparación de prompt (bloques 24–26, aún incompletos).

La última suite local registrada tuvo **115 pruebas aprobadas**. Las pruebas
del agente usan modelos simulados; también se conserva una ejecución real
con Gemini y datos ficticios, descrita más abajo.

La lectura de reportes, la conciliación automática y el cálculo de cobros
y pagos todavía no están implementados.

## Reglas de negocio iniciales

- El período mensual comprende desde el día 1 hasta el último día del mes.
- La firma del examen es requisito para cobro a centros y pago médico;
  no se requiere esperar su liberación.
- La fecha que determinará la imputación mensual está pendiente de confirmación.
- El tratamiento de los exámenes rechazados está pendiente de definición.
- Los casos sin una regla confirmada deben quedar señalados para revisión.

## Uso de inteligencia artificial

La IA apoya la explicación de hallazgos y la elaboración de resúmenes.

Las validaciones y los cálculos financieros se implementarán en Python
mediante reglas explícitas previamente confirmadas.
La aprobación de cobros y pagos corresponderá a una persona.

## Requisitos

- Git instalado.
- Python 3.14 utilizado durante el desarrollo en Windows.
- Acceso a internet.
- Una clave propia de Gemini API con acceso y cuota para
  `gemini-3.1-flash-lite`.

Una versión anterior de las dependencias se comprobó con Python 3.12 en
Linux y en una instalación limpia de Windows. Esas comprobaciones preceden
la incorporación del agente. Posteriormente, la usuaria confirmó en una copia
y entorno nuevos del mismo equipo: Python 3.14.7, `pip check` sin conflictos y
91 pruebas aprobadas con siete advertencias. La comprobación no equivale a una
prueba en otro equipo.

Las instrucciones siguientes corresponden a Windows con Git Bash.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/SusanaFa/IA-ACCENTURE-2026.git
cd IA-ACCENTURE-2026
```

Si el repositorio es privado, se necesita acceso autorizado para clonarlo.

### 2. Crear y activar el entorno virtual

```bash
py -m venv venv
source venv/Scripts/activate
```

La terminal debería mostrar `(venv)`.

Los comandos siguientes utilizan `python` dentro del entorno activado.

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
python -m pip check
```

La segunda instrucción comprueba si existen conflictos entre dependencias.

### 4. Configurar la credencial

```bash
cp .env.example .env
```

Abrir `.env` en un editor y reemplazar el valor de ejemplo de
`GEMINI_API_KEY` por una clave propia.

El archivo debe quedar en la raíz del proyecto.
No publicar la clave en código, capturas, registros ni commits.

La variable necesaria para el funcionamiento actual es:

```dotenv
GEMINI_API_KEY=YOUR_API_KEY
```

## Ejecución del cliente de texto

Desde la raíz del repositorio, con el entorno virtual activo:

```bash
python -m src.gemini_client
```

El programa solicita una pregunta. Para comprobar la conexión se puede escribir:

```text
Responde únicamente: Conexión con Gemini exitosa.
```

La ejecución correcta muestra una respuesta real del modelo.
El texto puede variar.

Este modo devuelve texto libre; no activa por defecto las instrucciones
ni el esquema del banco de prompts.

## Ejecución del banco de prompts

Desde la raíz del repositorio:

```bash
python -m prompts.check_consistency
```

El script ejecuta tres repeticiones de cada uno de estos prompts:

- `monthly_assignment`: imputación mensual sin regla confirmada.
- `status_change_review`: seguimiento de un examen entre períodos.
- `rejected_exam_review`: tratamiento pendiente de exámenes rechazados.

Cada petición utiliza instrucciones de sistema y un esquema de salida.
La respuesta debe contener exactamente:

| Campo             | Tipo    | Contenido                      |
| ----------------- | ------- | ------------------------------ |
| `summary`         | string  | Resumen en español.            |
| `requires_review` | boolean | Indicación de revisión humana. |

El script verifica que la respuesta sea un objeto JSON y comprueba sus
claves y tipos.

Los resultados se guardan en:

```text
prompts/consistency_results.json
```

Cada ejecución realiza nueve peticiones reales y reemplaza el registro
anterior. Requiere acceso y cuota disponibles.

El resultado guardado del 21 de noviembre de 2026 fue:

| Prompt                 | Respuestas válidas | Fallidas |
| ---------------------- | -----------------: | -------: |
| `monthly_assignment`   |                3/3 |        0 |
| `status_change_review` |                3/3 |        0 |
| `rejected_exam_review` |                3/3 |        0 |

Estos resultados demuestran consistencia estructural en esa corrida.
La corrección del contenido requiere revisión adicional; el script no
comprueba automáticamente las reglas de negocio ni el máximo de palabras.

## Modelo seleccionado

Proveedor: Google Gemini API.

Modelo predeterminado: `gemini-3.1-flash-lite`.

Se comparó con `gemini-3.5-flash-lite` mediante mediciones de latencia
y preguntas ficticias representativas de Examia.

La elección, los precios consultados, los resultados y las limitaciones
están en la [decisión de arquitectura](../docs/architecture_decision.md).

## Estimación de costo

`calculate_cost` utiliza `promptTokenCount` y `candidatesTokenCount`
de `usageMetadata`, junto con precios por token proporcionados como parámetros.

`register_cost` reutiliza ese cálculo y acumula la estimación en
`session_cost_usd`. El acumulado se reinicia al iniciar un nuevo proceso.

`generate_text` registra el costo cuando recibe las dos tarifas:
`input_price_per_token` y `output_price_per_token`.
Si se omiten ambas, devuelve el texto sin registrar costo.
Si se proporciona solo una, lanza `ValueError` antes de enviar la petición.

El registro ocurre una sola vez después del envío exitoso,
fuera del mecanismo de reintento. Si se agotan los intentos,
no se registra una estimación para esa consulta.
Si faltan datos de consumo, se informa el error sin alterar el acumulado.

El cálculo no contempla todos los posibles componentes facturables,
como tokens de razonamiento o tarifas de caché.
Es una estimación parcial, no una factura ni una confirmación
del cargo efectivo del proveedor.

## Organización del repositorio

| Ruta                               | Propósito                                                          |
| ---------------------------------- | ------------------------------------------------------------------ |
| `src/gemini_client.py`             | Preparación, envío y procesamiento de peticiones.                  |
| `src/list_models.py`               | Consulta del catálogo de modelos.                                  |
| `src/compare_models.py`            | Medición comparativa de latencia.                                  |
| `src/evaluate_models.py`           | Pruebas de calidad con casos ficticios.                            |
| `prompts/prompt_bank.py`           | Banco de instrucciones, ejemplos y esquemas.                       |
| `prompts/check_consistency.py`     | Ejecución y validación del banco.                                  |
| `prompts/consistency_results.json` | Registro de resultados obtenidos.                                  |
| `docs/architecture_decision.md`    | Comparación y elección del modelo.                                 |
| `docs/miniapp_architecture.png`    | Diagrama de arquitectura.                                          |
| `docs/evidencias/`                 | Capturas de las verificaciones realizadas.                         |
| `.env.example`                     | Plantilla de configuración sin credenciales reales.                |
| `requirements.txt`                 | Dependencias del entorno.                                          |
| `src/retry_client.py`              | Reintento con backoff exponencial, jitter y demostración simulada. |
| `src/rate_limit_trial.py`          | Ensayo acotado de diez consultas reales con costo estimado.        |
| `tests/test_gemini_client.py`      | Pruebas de clasificación HTTP, costos e interfaz pública.          |
| `tests/test_retry_client.py`       | Pruebas de recuperación, pausas y agotamiento de intentos.         |
| `src/exam_tools.py`                | Consulta de reglas y límites de un período mensual.                |
| `src/exam_classic_agent.py`        | Agente con herramientas, pasos intermedios y memoria por sesión.    |
| `src/exam_classic_trial.py`        | Ensayo del agente con Gemini y trazas de datos ficticios.          |
| `src/approval_simulation.py`       | Ejercicio aislado de aprobación, sin acciones reales.              |
| `src/rag_corpus.py`                | Carga y fragmentación de documentos de práctica.                  |
| `src/rag_prompt.py`                | Contexto y prompt para fragmentos con fuentes.                     |
| `docs/rag_corpus/`                 | Cinco documentos de práctica para el futuro índice.              |
| `docs/agent_autonomy.md`           | Riesgos, revisión humana y límites del agente.                    |
| `docs/work_plan.md`, `docs/work_log.md` | Plan, avances y evidencias del trabajo.                       |

## Ejecución del ensayo de consultas consecutivas

Desde la raíz del repositorio, con el entorno virtual activo:

```bash
python -m src.rate_limit_trial
```

Realiza hasta diez consultas reales, cada una con hasta tres intentos HTTP.
Puede generar cargos y se detiene ante el primer error definitivo.
No garantiza que se alcance un límite de uso.

## Manejo de errores

El cliente controla:

- Preguntas vacías o de tipo incorrecto.
- Clave ausente.
- Instrucciones o esquemas con formato de entrada inválido.
- Errores de conexión y tiempo de espera.
- Respuestas HTTP de error, incluidos problemas de acceso y cuota.
- Respuestas HTTP que no contienen JSON válido.
- Campos o elementos faltantes al extraer el texto.
- Texto generado que no puede interpretarse como un objeto JSON.
- Claves faltantes, adicionales o con tipos incorrectos.

Un mensaje de error controlado permite entender la falla, pero no cuenta
como una petición exitosa para verificar el Gate 1.

## Datos y credenciales

Los ejemplos utilizados son ficticios.
No se incluyen reportes reales ni datos personales de pacientes.

`.gitignore` excluye `.env`, los entornos virtuales y los archivos
temporales de Python. `.env.example` contiene únicamente valores de ejemplo.

## Registro del ensayo de instalación limpia

- Fecha: 2026-11-24.
- Entorno: Windows, Git Bash y Python 3.14.7.
- Copia independiente: `gate1-clean-check`.
- Dependencias instaladas mediante `python -m pip install -r requirements.txt`.
- Verificación: `python -m pip check` no detectó conflictos.
- Ejecución: el cliente recibió una respuesta real de Gemini:
  “Instalación limpia de Examia verificada”.
- Seguridad: `.env` y `venv/` están ignorados; `.env` no está versionado.
- La copia de prueba quedó sin cambios pendientes en Git.

Se observó un HTTP 400 en el primer intento debido a que no se encontraba la API_KEY correcta. Las ejecuciones posteriores
fueron exitosas.

Evidencias:

- [Ejecución y seguridad](../docs/evidencias/gate1-clean-install.png)
- [Python y dependencias](../docs/evidencias/gate1-dependencies-check.png)

El ensayo se realizó en una carpeta y un entorno virtual nuevos del mismo
computador; no equivale a una prueba en otro equipo ni valida las
dependencias agregadas después de esa fecha.

## Ensayo de consultas consecutivas — M2

- Modelo: gemini-3.1-flash-lite.
- Nivel del proyecto: Tier 1.
- Límite mostrado: 4.000 solicitudes por minuto.
- Consultas iniciadas: 10.
- Consultas exitosas: 10.
- Duración: 16,16 segundos.
- Costo estimado de entrada y salida: USD 0,000043.
- Reintentos observados: ninguno.
- HTTP 429: no observado durante este ensayo.

Las consultas reales y el registro de costos funcionaron.
El backoff, el agotamiento de intentos y la ausencia de
registros de costo ante fallos se comprobaron mediante simulaciones.

Este ensayo no demuestra recuperación ante un HTTP 429 real.
El costo informado es una estimación parcial, no un cargo
confirmado en la facturación del proveedor.

## Pruebas unitarias del cliente modular — M2

Ejecutar desde la raíz, con el entorno virtual activo:

```bash
python -m pytest tests/test_gemini_client.py tests/test_retry_client.py -v
```

Resultado observado: 17 passed in 0.40s.

Cobertura de escenarios:

- Clasificación HTTP: 401, 403, 429, 400, 500 y 503.
- Respuesta JSON exitosa.
- Recuperación mediante reintentos y espera exponencial con jitter.
- Propagación inmediata de errores no reintentables.
- Agotamiento de intentos.
- Cálculo y acumulación del costo estimado.
- Registro único de costo tras recuperarse de fallos.
- Ausencia de registro de costo al agotarse los intentos.
- Conversión del error final y propagación del error de acceso.
- Transmisión de `system_instruction` desde `generate_text`, separada de la pregunta.

Las pruebas utilizan mocks para el envío HTTP y las pausas,
tarifas ficticias y un fixture que aísla el acumulado de costos.
No requieren una API key real.

En esta versión, HTTP 429 y HTTP 500+ producen TimeoutError
como convención interna para activar el reintento.

Estas pruebas no demuestran recuperación ante un HTTP 429 real.

## Pipeline de procesamiento de texto — Bloque 15

Funciones disponibles en `src/text_pipeline.py`:
`clean_text`, `tokenize`, `process_text` y `reference_word_overlap`.

La métrica calcula la proporción de palabras únicas de la referencia
presentes en la respuesta. Ambos textos se procesan antes de compararlos.

### Ensayo con respuestas reales

Se obtuvieron tres respuestas reales de Gemini sobre reglas del prototipo,
sin datos de pacientes.

| Caso                | Coincidencia cruda | Coincidencia procesada |
| ------------------- | -----------------: | ---------------------: |
| Firma requerida     |             44,4 % |                 66,7 % |
| Imputación mensual  |             12,5 % |                 12,5 % |
| Exámenes rechazados |             20,0 % |                 40,0 % |

La normalización modificó la puntuación en dos casos.
El caso de imputación mensual mostró una coincidencia baja pese a expresar
una idea cercana, aunque menos precisa que la referencia.

La métrica ignora el orden, las repeticiones y el significado;
no sustituye la revisión del contenido.

Evidencia con preguntas, referencias, respuestas, tokens y puntuaciones:
[Resultados del ensayo](../docs/evidencias/pipeline_results_20261126_232536_445987.json).

Ejecutar el ensayo: `python -m src.pipeline_trial`.
Realiza consultas reales y puede generar cargos.

Pruebas del pipeline: `python -m pytest tests/test_text_pipeline.py -v`.
Resultado observado: 10 passed in 0.07s.

## Métricas léxicas — Bloque 16

`src/text_metrics.py` implementa:

- `count_matches`: cuenta coincidencias respetando las repeticiones.
- `calculate_precision_recall_f1`: calcula precisión, recall y F1.
- `calculate_metrics`: procesa ambos textos antes de medirlos.
- `summarize_metrics`: promedia cada métrica dando igual peso a cada caso.

### Evaluación de respuestas reales conservadas

Se reutilizaron las tres respuestas de Gemini guardadas en el Bloque 15.
Esta evaluación no realizó nuevas consultas a la API.

| Caso                | Precisión | Recall |     F1 |
| ------------------- | --------: | -----: | -----: |
| Firma requerida     |    53,8 % | 70,0 % | 60,9 % |
| Imputación mensual  |    12,5 % | 11,1 % | 11,8 % |
| Exámenes rechazados |    40,0 % | 36,4 % | 38,1 % |
| Promedio por caso   |    35,4 % | 39,2 % | 36,9 % |

Los porcentajes miden coincidencia léxica, no corrección factual.
El F1 promedio es el promedio de los F1 individuales.
Ordenar por menor F1 orienta la revisión, pero no identifica
automáticamente las respuestas incorrectas.

La evidencia conserva preguntas, referencias, respuestas, métricas,
promedios y la identificación del archivo de origen.

[Resultados de métricas](../docs/evidencias/metrics_results_20261210_010420_367242.json)

Ejecutar la evaluación sobre la evidencia del Bloque 15:

```bash
python -m src.metrics_trial
```

Ejecutar todas las pruebas:

```bash
python -m pytest tests/ -v
```

Resultado observado: 40 passed in 0.25s.

## Interpretación cualitativa — Bloque 17

Se generaron y evaluaron 20 respuestas reales sobre escenarios del prototipo.

Promedios por caso:

- Precisión: 32,3 %.
- Recall: 47,8 %.
- F1: 37,3 %.

Se revisaron manualmente diez casos: cinco con menor F1 y cinco con
mayor F1, aplicando corrección factual, completitud y contradicción.

- [Resultados y respuestas originales](../docs/evidencias/evaluation_results.json)
- [Revisión manual](../docs/manual_review.md)
- [Límites y recomendación de uso](../docs/metric_limits.md)

El ensayo se retomó después de un timeout, conservando las nueve
respuestas ya guardadas. Ese incidente no fue un HTTP 429.

La revisión identifica limitaciones tanto de la métrica como del
contexto proporcionado en las preguntas. Los puntajes no autorizan
operaciones financieras ni sustituyen la revisión humana.

## Bloque 18 — Cadena de revisión con LangChain

Se implementó una cadena de tres llamadas dependientes:
extracción de hallazgos, propuesta de mejoras y resumen final.

Utiliza tres PromptTemplate, StrOutputParser y adaptadores
RunnableLambda conectados mediante el operador `|`.

La entrada es `docs/manual_review.md`. El modelo se recibe
como parámetro para permitir pruebas con un modelo simulado.

### Archivos

- [Cadena](../src/review_chain.py)
- [Script de ejecución](../src/review_chain_trial.py)
- [Prueba con modelo simulado](../tests/test_review_chain.py)
- [Revisión de resultados y limitaciones](../docs/review_chain_observations.md)

### Ejecución

Requiere GEMINI_API_KEY en `.env`.
Desde la raíz del proyecto:

```bash
python -m src.review_chain_trial
```

La ejecución consulta Gemini y guarda la entrada, las salidas
intermedias y el resultado final en `docs/evidencias/`.
Si falla una etapa, conserva las respuestas ya registradas.

### Evidencias

- [Primera corrida](../docs/evidencias/review_chain_results_20261217_031523_989739.json)
- [Segunda corrida](../docs/evidencias/review_chain_results_20261217_032210_319716.json)

Se ajustaron las plantillas tras revisar la primera corrida.
La segunda conservó mejor los casos y corrigió la interpretación
del rol esperado, pero todavía perdió precisión en algunas reservas.

La prueba simulada comprueba tres llamadas, transmisión entre
etapas y salida textual; no garantiza fidelidad semántica.
Los resultados requieren revisión humana.

Este conector utiliza sus propios reintentos y no registra
costos en el acumulador del cliente REST del proyecto.

## Bloque 19 — Enrutamiento condicional de soporte

Se implementó un clasificador de mensajes ficticios de soporte
con tres rutas de respuesta: question, complaint y suggestion.

RunnablePassthrough.assign conserva la entrada y agrega la
categoría. RunnableBranch selecciona una sola ruta.
Las categorías unknown e inesperadas reciben una respuesta
fija de aclaración, sin una segunda consulta al modelo.

### Archivos

- [Clasificador y rutas](../src/support_router.py)
- [Script de ejecución](../src/support_router_trial.py)
- [Pruebas simuladas](../tests/test_support_router.py)
- [Revisión de resultados](../docs/support_router_observations.md)

### Ejecución

Requiere GEMINI_API_KEY en `.env`.
Desde la raíz del proyecto:

```bash
python -m src.support_router_trial
```

La ejecución consulta Gemini con cuatro mensajes ficticios
y guarda resultados después de cada caso.

### Evidencias

- [Primera corrida](../docs/evidencias/support_router_results_20261217_034925_977990.json)
- [Segunda corrida](../docs/evidencias/support_router_results_20261217_035406_482648.json)

En ambas corridas, las cuatro clasificaciones coincidieron
con las expectativas definidas previamente.

Tras ajustar los prompts, la segunda respuesta de sugerencia
dejó de afirmar que la propuesta había sido registrada.
Persisten contenido irrelevante y expresiones que pueden
sugerir un canal de atención humana no implementado.

La ruta guardada se deriva de la categoría según las
condiciones del código; no constituye instrumentación
independiente de la rama ejecutada.

### Validación y alcance

Nueve pruebas simuladas verifican normalización, transmisión
del mensaje y contexto, selección exclusiva de rutas y
respaldo sin segunda llamada al modelo.

Suite completa observada: 50 pruebas aprobadas.

Estas pruebas no garantizan fidelidad semántica.
Los cuatro casos no permiten estimar desempeño general.
El contexto es ficticio y las respuestas requieren revisión humana.
El prototipo no registra solicitudes ni conecta con soporte humano.

## Bloque 20 — Respaldo ante fallos técnicos

Se implementó build_resilient_chain mediante with_fallbacks.
Envuelve una cadena y devuelve una respuesta fija ante
errores seleccionados de conexión, timeout y límite de uso.

No reintenta la cadena principal ni consulta otro modelo.
Los errores de autenticación, permisos y petición inválida
siguen propagándose.

### Archivos

- [Implementación](../src/support_resilience.py)
- [Pruebas simuladas](../tests/test_support_resilience.py)
- [Alcance y limitaciones](../docs/support_resilience_observations.md)

### Validación

```bash
python -m pytest tests/test_support_resilience.py -v
```

Doce pruebas simuladas verifican éxito, respaldo, fallos
en ambas etapas del enrutador y propagación de errores
no contemplados.

Suite completa observada: 62 pruebas aprobadas.

No se provocaron errores reales de Gemini ni se verificó
recuperación ante un HTTP 429 real.

## Bloques 21 y 22 — Agente, herramientas y memoria

El [agente clásico](../src/exam_classic_agent.py) utiliza `AgentExecutor`,
expone los pasos intermedios y recibe el modelo como parámetro. Dispone de
dos [herramientas](../src/exam_tools.py): `get_exam_rule` consulta reglas
confirmadas o pendientes; `get_monthly_period` calcula los límites de un
mes con parámetros estructurados. Ninguna autoriza o ejecuta pagos o cobros.

La memoria mantiene las conversaciones separadas por identificador de
sesión y se pierde al terminar el proceso. Las clases de memoria empleadas
para seguir el ejemplo del curso generan advertencias de obsolescencia en
la versión instalada de LangChain.

Una [ejecución real con Gemini y datos ficticios](../docs/evidencias/ensayo_gemini_2.jsonl)
mostró una llamada a cada herramienta, continuidad entre dos turnos y
ausencia del dato de una sesión en otra. Es una sola ejecución y no
garantiza el comportamiento general. Se conserva también el archivo vacío
del primer intento, que falló antes de completar el ensayo.

La demostración local con respuestas programadas no consume API:

```bash
python -m src.exam_agent_demo
```

El [ensayo clásico](../src/exam_classic_trial.py) sí realiza consultas reales,
puede generar cargos y necesita la credencial configurada en el entorno;
este script no carga `.env`. Usa exclusivamente datos ficticios. El archivo
JSONL indicado debe ser nuevo: no se sobrescriben evidencias existentes.
Si la ejecución falla, puede quedar un archivo vacío.

```bash
python -m src.exam_classic_trial --model gemini-3.1-flash-lite --trace-file docs/evidencias/ensayo_nuevo.jsonl
```

## Bloque 23 — Límites de autonomía y trazas

El [documento de autonomía](../docs/agent_autonomy.md) clasifica las dos
herramientas de consulta, describe la revisión de trazas y propone pasos
ante un comportamiento inesperado. Las respuestas requieren revisión humana.

`src/approval_simulation.py` es un ejercicio separado de aprobación y rechazo
en memoria. No está conectado al agente, no autentica a la persona que
decide y no protege operaciones reales. Las trazas conservadas son ejemplos
de aprendizaje, no un sistema de auditoría de producción.

## Bloques 24–26 — Avance de RAG

Se creó un [corpus de cinco documentos de práctica](../docs/rag_corpus/) basado
en las reglas y límites conocidos de Examia. `src/rag_corpus.py` los carga y
divide en fragmentos con información de fuente; `src/rag_prompt.py` prepara
un contexto y un prompt que solicita citar las fuentes recibidas.

El prototipo puede crear y reabrir un índice Chroma mediante `src/rag_index.py`
y usa `src/rag_pipeline.py` para recuperar fragmentos y preparar una respuesta
con fuentes. Se comprobó la persistencia tanto con embeddings simulados como
en un ensayo real con Gemini y el corpus de práctica.

## Bloques 27 y 28 — Evaluación y medición RAG

`src/rag_evaluation.py` calcula precisión y recall por identificador único de
fragmento, a partir de etiquetas definidas previamente. `src/rag_trial.py`
contiene ocho preguntas de práctica, registra resultados por caso y mide el
tiempo de indexación, recuperación y generación. La recuperación incluye el
tiempo de embedding de la consulta. Las métricas miden recuperación frente
a esas etiquetas; no verifican por sí solas la respuesta o sus citas.

El ensayo real necesita credencial en el entorno y consume API. Crea un
directorio de índice y un archivo de resultados nuevos; si falla, conserva los
resultados parciales. El registro declara desconocido el costo total cuando
faltan tarifas o conteos de embeddings; los tiempos simulados no representan
la latencia real. Revisar manualmente los resultados y las citas.

```bash
python -m src.prompt_review_demo --release-file prompt_selection.json
python -m src.rag_trial --embedding-model gemini-embedding-001 --model gemini-3.1-flash-lite --index-dir docs/evidencias/rag_index_nuevo --output docs/evidencias/rag_trial_nuevo.jsonl --release-file prompt_selection.json
```

La [primera ejecución real](../docs/evidencias/rag_trial_01.jsonl) obtuvo una
precisión media de 0,375 y un recall medio de 1,0 en ocho preguntas, con
`k=3` y las etiquetas previamente definidas. El tiempo total medio por
consulta fue 4,91 segundos y la indexación tardó 1,54 segundos. Son resultados
de una corrida pequeña y dependen de esas etiquetas; no prueban calidad general.

En el caso «¿Hay que esperar la liberación?», la primera respuesta atribuyó
la espera a la firma, una condición no confirmada. Tras ajustar el prompt,
una [segunda ejecución del caso](../docs/evidencias/rag_trial_caso_02.jsonl)
volvió a relacionar la liberación con cumplir el requisito de firma de forma
ambigua. Además se corrigió una frase ambigua en el propio corpus: la regla
se refiere a no esperar la liberación para cobrar o pagar, sin definir el
orden de firma y liberación. Un índice nuevo guarda una huella del corpus y
el ensayo rechaza los índices desactualizados. Se añadió una salvaguarda local para preguntas que contienen
«liberaci»: muestra la regla confirmada si recupera la fuente y, si no,
solicita revisión humana. Guarda la respuesta original en `model_answer`.
La regla es limitada. En una [nueva ejecución real](../docs/evidencias/rag_trial_02.jsonl)
con el corpus corregido, tanto la respuesta original como la mostrada expresaron
correctamente la condición de cobro y pago; la salvaguarda se aplicó a la
respuesta mostrada. Recuperar y citar la fuente correcta no garantiza interpretarla correctamente. No usar
estas respuestas para decisiones financieras. El costo total no se pudo calcular porque no se registraron los
tokens de embeddings ni se proporcionaron tarifas.

La [revisión de costo y latencia](../docs/rag_cost_review.md) estima por separado
el costo de generación de las ocho respuestas a partir de los tokens registrados
y tarifas publicadas; el costo total, incluidos embeddings, sigue sin determinarse.

La segunda ejecución de ocho preguntas registró precisión media de 0,375,
recall medio de 1,0 y tiempo total medio de 1,63 segundos por consulta. El
cambio en el corpus también modificó su fragmentación, lo que limita la
comparación directa con la primera corrida.

La réplica guiada del bloque 25 se ejecutó fuera del repositorio con embeddings
reales: la salida compartida informó cinco fragmentos y cinco elementos al
reabrir el índice, como espera la actividad. El ejercicio no se entrega ni se
commitea. La consulta completa de algunas actividades de Skillnest sigue pendiente.

## Suite actual y registro de trabajo

Desde la raíz del proyecto, con el entorno virtual activo:

```bash
python -m pytest tests -q -p no:cacheprovider
```

Último resultado registrado: **115 pruebas aprobadas y siete advertencias de
obsolescencia**. Las pruebas de la suite son locales y simuladas; no
sustituyen la revisión de la ejecución real ni una aprobación académica.
Los antecedentes y tareas pendientes se detallan en el
[plan](../docs/work_plan.md) y el [registro de trabajo](../docs/work_log.md).

## Bloque 29 — Dataset para personalización

El [dataset de práctica](../src/dataset_tuning.py) contiene 16 consultas ficticias
distribuidas por igual entre cuatro temas: firma, imputación mensual, exámenes
rechazados y otros. Su salida es un JSON con el tema de la consulta: no decide
imputaciones, pagos ni tratamientos de exámenes.

La ejecución local construye ejemplos `TuningExample`, cuenta las categorías y
valida entradas vacías o duplicadas, JSON, claves y categorías permitidas:

```bash
python -m src.dataset_tuning
```

Resultado observado: 16 ejemplos, cuatro por categoría y cero problemas.
Las [pruebas](../tests/test_dataset_tuning.py) también introducen ejemplos
incorrectos para comprobar que el validador los detecta. La validación no
demuestra que un modelo generalice ni que las etiquetas sean suficientes para
uso real; no se ha enviado ningún entrenamiento ni se ha personalizado un modelo.
El SDK `google-genai==3.9.0`, ya instalado previamente como dependencia
transitiva, se declaró explícitamente en `requirements.txt`.

## Bloque 30 — Decisión de personalización

La [decisión documentada](../docs/personalization_decision.md) compara RAG,
fine-tuning completo, PEFT y soft-prompting para Examia, considerando datos,
infraestructura y tiempo. Propone mantener RAG con fuentes revisadas y reglas
financieras explícitas; es una decisión provisional y no demuestra viabilidad
en producción. El método de cinco preguntas conserva el plazo de iteración como
desconocido y explora dos escenarios sin convertirlos en hechos. No se inventaron
costos ni se entrenó un modelo.

Hay una [muestra de 20 consultas ficticias](../src/classifier_evaluation.py)
para medir la validez del formato y, por separado, la clasificación del tema.
La [ejecución real](../docs/evidencias/clasificador_20_01.jsonl) produjo 0/20
formatos inválidos y 20/20 temas coincidentes. Es una muestra pequeña y no
representa una evaluación de un modelo ajustado. Su ejecución realiza 20
llamadas a la API y no usa datos reales.

## Bloque 31 — Observabilidad y filtro de contexto

El flujo RAG incorpora identificadores por consulta, eventos estructurados y
un filtro heurístico sobre el contexto recuperado. Si algún fragmento resulta
sospechoso o no hay contexto, solicita revisión humana sin consultar al modelo. El filtro no
detecta todas las inyecciones y puede tener falsos positivos.

Los eventos omiten preguntas, respuestas y contenido; el destino del registro
debe configurarse explícitamente. Véanse [implementación y límites](../docs/rag_observability.md)
y las [pruebas locales](../tests/test_rag_observability.py). Los tokens de
embeddings y el costo total de RAG siguen sin medirse.

## Bloque 32 — Riesgos y versiones de prompts

La [matriz de riesgos](../docs/ai_risk_matrix.md) relaciona riesgos, puntajes
iniciales aceptados para el prototipo, sensibilidad, controles y brechas. El
[registro de prompts](../docs/prompt_versioning.md) conserva dos versiones con
huellas SHA-256, metadatos, comparación de textos y una demostración de pausa
para revisión humana mediante LangGraph.

La demostración solicita una decisión en la terminal y puede crear una
selección local de versión. El flujo RAG exige una selección válida antes de
consultar el índice o el modelo. El archivo puede fabricarse fuera del grafo:
no autentica a la persona ni constituye una puerta segura de despliegue real.
Las pruebas de aprobación y rechazo son locales y simuladas.

## Gate 2 — revisión inicial

El flujo RAG comprueba que las respuestas mencionen al menos una fuente `.txt` recuperada y no incluyan nombres `.txt` ajenos; si falla, pide revisión humana. Esta comprobación de nombres no verifica que cada afirmación esté respaldada por la fuente. En un [ensayo real posterior](../docs/evidencias/gate2_trial_02.jsonl), ocho respuestas citaron fuentes recuperadas; el rechazo de citas inválidas se probó con modelos simulados.

Los eventos propios de RAG evitan incluir deliberadamente preguntas y respuestas; se probaron con datos ficticios. El ensayo guarda preguntas y respuestas en JSONL y Chroma conserva los documentos indexados. No se han auditado todos los registros de dependencias o proveedores ni los controles de acceso y retención; utiliza este prototipo solo con datos ficticios.

## Módulo 3 — bloques 33–36 en preparación

La [ficha de diseño](../docs/ficha_diseno_funcional.md), la [autorrevisión](../docs/revision_alcance.md) y el [contraste de las consignas](../docs/course_review_33_36.md) describen el alcance. Las horas disponibles y el costo actual no se han confirmado. El contenedor está previsto para una unidad posterior.

El servicio de práctica está dividido en `servicio/schemas.py`, `servicio/logic.py`, `servicio/errors.py` y `servicio/main.py`. Con el entorno virtual activo y dependencias instaladas, desde la raíz:

```bash
python -m uvicorn servicio.main:app --host 127.0.0.1 --port 8000
```

La documentación se encuentra en `http://127.0.0.1:8000/docs`. El servicio ofrece `GET /health`, `GET /rules/{topic}`, `GET /periods/{year}/{month}` y `POST /queries`. Las reglas y períodos no llaman a Gemini. La consulta RAG devuelve 503 si no se configuran `EXAMIA_INDEX_DIR`, `EXAMIA_PROMPT_RELEASE`, `EXAMIA_GEMINI_MODEL` y `EXAMIA_EMBEDDING_MODEL`; también requiere la credencial del proveedor en el entorno y puede generar cargos. No lee `.env`. Usa solamente el índice y corpus ficticios de práctica, con el mismo modelo de embeddings de su creación.

La tabla `casos.py` contiene casos compartidos entre `tests/test_api.py`, `cliente_externo.py` y `registrar_pruebas.py`. La suite completa tuvo 145 pruebas aprobadas y la [prueba HTTP local](../docs/registro_pruebas.md) pasó los 12 casos de la tabla. La consulta RAG exitosa de la suite se ejecutó con una respuesta simulada; la tabla HTTP externa no prueba una consulta RAG exitosa ni llama a Gemini. El prototipo no tiene autenticación y no debe exponerse públicamente ni procesar datos reales. Los registros de Uvicorn y dependencias, incluidas trazas de errores, no están auditados para información sensible.

## Bloque 37 — imagen Docker local

`Dockerfile`, `.dockerignore` y `requirements-container.txt` preparan una imagen del servicio con usuario no root y comprobación de salud. Las dependencias de la imagen están separadas sin alterar la instalación local existente. El contexto excluye credenciales e índices; la selección de prompt y el índice no se incluyen en la imagen. La etiqueta `python:3.14-slim` puede cambiar con el tiempo y las dependencias transitivas no están fijadas: aún no se garantiza una reconstrucción idéntica.

```bash
python verificar_dockerfile.py
docker build -t examia:0.1 .
python verificar_imagen.py examia:0.1
```

La comprobación estática pasó siete reglas orientativas. Se construyó localmente `examia:0.1` con Docker 29.7.2 y la [prueba final](../docs/registro_bloque_37.md) pasó seis comprobaciones, incluidos los 12 casos HTTP. La revisión de archivos se limita a dos rutas y la prueba no incluye una consulta RAG exitosa. Para RAG se necesitarían configuración, índice y selección externos; la imagen por sí sola no configura Gemini. No usar datos reales ni exponer el puerto públicamente.

## Bloques 38–41 — composición y ejecución integral en preparación

La [revisión de las consignas](../docs/course_review_38_41.md) describe los pendientes. `compose.yaml` prepara una API y una interfaz con puertos locales `127.0.0.1:18000` y `127.0.0.1:18080`; la interfaz usa la dirección interna `http://api:8000`. El modo de la composición es **simulado explícito**: usa corpus ficticio, recuperación por temas y un modelo de práctica sin llamadas a Gemini. No es una alternativa que se active automáticamente cuando falle el proveedor real. Se monta en lectura la selección de prompt de práctica registrada en `docs/evidencias/gate2_prompt_01.json`.

Para evitar que Compose lea automáticamente un archivo `.env` local, se indica un archivo sin secretos en cada comando:

```bash
docker compose --env-file config/compose.defaults config --quiet
docker compose --env-file config/compose.defaults build
docker compose --env-file config/compose.defaults up -d --wait
```

Si el arranque tiene éxito, la interfaz se encuentra en `http://127.0.0.1:18080` y la salud de la API en `http://127.0.0.1:18000/health`. Para detener únicamente esa composición iniciada manualmente:

```bash
docker compose --env-file config/compose.defaults down
```

`python verificar_stack.py --output docs/evidencias/escenarios_01.jsonl` ejecuta una prueba con proyecto temporal propio; ese archivo de salida debe ser nuevo. `registrar_ejecucion.py` genera un registro a partir de una evidencia existente. La composición se probó con 15 escenarios ficticios: dos ajustes llevaron la línea de base de 13/15 a 15/15. La [reproducción técnica desde un clon remoto](../docs/revision_copia_limpia.md) obtuvo 155 pruebas y 15 escenarios aprobados en un entorno nuevo, usando etiquetas de imagen separadas. Falta la revisión cruzada humana. No introducir datos reales ni claves en la interfaz o los archivos de evidencia.

### Variables de entorno

La composición fija `EXAMIA_MODE=simulated` y `EXAMIA_PROMPT_RELEASE=/practice/prompt.json` en la API, y `API_URL=http://api:8000` en la interfaz. Son valores de práctica, no credenciales. El archivo `config/compose.defaults` no contiene secretos y se pasa explícitamente para evitar la lectura automática de un `.env` local. El modo simulado no usa Gemini.

### Cómo arrancar

Desde la raíz de una copia del repositorio, con Docker y Compose funcionando y los puertos locales 18000 y 18080 libres:

```bash
docker compose --env-file config/compose.defaults up -d --build --wait
```

Cuando termine, la API está en `http://127.0.0.1:18000/docs` y la interfaz en `http://127.0.0.1:18080`. El comando construye y arranca la composición local; no publica imágenes.

### Cómo comprobar que funciona

1. Ejecuta `docker compose --env-file config/compose.defaults ps` y comprueba que `api` e `interface` indican `healthy`.
2. Abre `http://127.0.0.1:18080`, pregunta `¿Qué exige la firma?` y comprueba que la respuesta menciona `02_firma.txt` y el modo `simulated`.
3. Para repetir los escenarios automatizados, instala las dependencias de `requirements.txt` en un entorno Python separado y, con la composición manual detenida, ejecuta `python verificar_stack.py --output docs/evidencias/revision_nueva.jsonl`. El archivo indicado debe ser nuevo. El script crea y retira su propia composición temporal; debe mostrar los resultados de los 15 escenarios.

### Cómo detener

Para apagar la composición que se arrancó manualmente desde esta copia:

```bash
docker compose --env-file config/compose.defaults down
```

### Problemas frecuentes

- Si un puerto está ocupado, identifica el proceso antes de actuar o cambia el puerto de la izquierda en `compose.yaml`; actualiza también las direcciones usadas para la prueba.
- Si la interfaz devuelve 502, comprueba la salud de la API. Trata los logs de Docker como información restringida y no compartas su contenido sin revisarlo.
- Si falla el montaje del prompt, verifica que exista `docs/evidencias/gate2_prompt_01.json` en la copia. No uses selecciones ni índices que contengan datos reales.

Para sincronizar un índice de práctica existente, `src.rag_index.update_index(corpus_dir, index_dir, embeddings)` añade o actualiza fragmentos y retira los que ya no pertenecen al corpus. Conserva los fragmentos sin cambios y devuelve sus cantidades. Usa el mismo modelo de embeddings con el que se creó el índice y un solo proceso escritor; estas condiciones no se comprueban automáticamente. Si la actualización falla, hay que reintentarlo antes de abrir el índice. Se ha probado localmente con embeddings simulados, no con Gemini.

La [revisión del Gate 2](../docs/gate2_review.md) contrasta la rúbrica, los cuatro
criterios no compensables y la evidencia disponible. El autochequeo local
`python -m pytest tests/test_gate2.py -q -p no:cacheprovider` aprobó cuatro
pruebas con embeddings y respuestas simulados; no acredita por sí solo la
aprobación académica ni la ejecución del flujo actual con la API real.
