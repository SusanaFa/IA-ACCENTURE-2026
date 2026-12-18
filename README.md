# Examia — apoyo a la conciliación de exámenes

Examia es un proyecto de aprendizaje de la Especialización en Inteligencia Artificial de Skillnest y Accenture. Su objetivo es ayudar a explicar resultados y preparar resúmenes para la conciliación mensual de exámenes, con revisión humana.

La versión actual es un **prototipo de práctica con datos ficticios**. Permite consultar reglas, calcular los límites de un mes y probar una consulta con fuentes mediante una interfaz y una API. La lectura de reportes reales, la conciliación automática y la ejecución de cobros o pagos aún no están implementadas.

## Reglas de negocio

- El período mensual va desde el primer hasta el último día del mes.
- La firma del examen es requisito para cobrar al centro y pagar al médico; no es necesario esperar su liberación para esos fines.
- La fecha de imputación mensual y el tratamiento de exámenes rechazados siguen pendientes de definición. Los casos que dependan de ellas requieren revisión humana.
- La IA puede explicar y resumir; las reglas y cálculos financieros deben ser explícitos, confirmados y revisados por una persona.

## Requisitos

Para probar la aplicación simulada necesitas:

- Git y Docker Desktop con el motor iniciado y Docker Compose disponible.
- Conexión a internet para descargar las imágenes y dependencias durante la primera construcción.
- Los puertos locales **18000 y 18080** disponibles.

Para ejecutar las pruebas Python necesitas además **Python 3.14**. La práctica con Docker **no requiere una clave de Gemini**. Usa solamente datos ficticios: el prototipo no tiene autenticación y no está preparado para exposición pública ni para datos reales.

## Variables de entorno

La composición ya configura el modo de práctica mediante `EXAMIA_MODE=simulated`, la selección de prompt con `EXAMIA_PROMPT_RELEASE` y la conexión interna entre servicios con `API_URL`. No tienes que definir estas variables para seguir los pasos de abajo.

Cada comando de Compose utiliza `config/compose.defaults`, un archivo sin secretos, para evitar la lectura automática de un archivo `.env` local. No coloques claves en el código, el repositorio, imágenes, capturas ni evidencias.

## Cómo arrancar

En una terminal, clona el repositorio y entra en su carpeta:

```bash
git clone https://github.com/SusanaFa/IA-ACCENTURE-2026.git
cd IA-ACCENTURE-2026
```

Si ya tienes una copia, abre la terminal en la carpeta que contiene `compose.yaml`. Comprueba Docker y construye la aplicación:

```bash
docker --version
docker compose --env-file config/compose.defaults up -d --build --wait
```

La primera construcción puede tardar varios minutos. Al terminar:

- Interfaz de práctica: **http://127.0.0.1:18080**
- Documentación de la API: **http://127.0.0.1:18000/docs**
- Salud de la API: **http://127.0.0.1:18000/health**

## Cómo comprobar que funciona

1. Ejecuta el siguiente comando y comprueba que `api` e `interface` aparezcan como `healthy`:

   ```bash
   docker compose --env-file config/compose.defaults ps
   ```

2. Abre la interfaz, escribe **«¿Qué exige la firma?»** y pulsa **Consultar**. La respuesta debe mostrar la fuente `02_firma.txt` y el modo `simulated`.
3. Si quieres revisar los contratos disponibles, abre la documentación de la API. Encontrarás `GET /health`, `GET /rules/{topic}`, `GET /periods/{year}/{month}` y `POST /queries`.

La recuperación y el modelo de esta demostración son simulados. No validan el comportamiento de Gemini ni aseguran que una fuente respalde cada afirmación en casos no probados.

## Cómo detener

Desde la misma carpeta y para detener la composición que iniciaste:

```bash
docker compose --env-file config/compose.defaults down
```

## Pruebas automatizadas

En Windows con Git Bash, desde la raíz del proyecto:

Si ya existe la carpeta `venv`, omite el primer comando y activa el entorno existente.

```bash
py -m venv venv
source venv/Scripts/activate
python -m pip install -r requirements.txt
python -m pip check
python -m pytest tests -q -p no:cacheprovider
```

Para repetir los escenarios de la composición, primero detén la composición manual con el comando anterior. Después usa un nombre de archivo nuevo para conservar evidencias previas:

```bash
python verificar_stack.py --output docs/evidencias/escenarios_nuevos.jsonl
```

El script inicia una composición temporal propia, ejecuta los escenarios con datos ficticios y la detiene al terminar. La última verificación desde una copia remota tuvo **155 pruebas aprobadas**, con 8 advertencias de dependencias, y **15 de 15 escenarios aprobados**. Detalles y límites: [revisión desde copia limpia](docs/revision_copia_limpia.md).

## Problemas frecuentes

- **Docker no responde:** abre Docker Desktop, espera a que el motor esté activo y repite `docker --version` y `docker compose version`.
- **Un puerto está ocupado:** identifica el proceso que lo usa o cambia el puerto de la izquierda en `compose.yaml`; actualiza también las direcciones que utilices para probar.
- **La interfaz responde 502:** comprueba que la API esté sana con `docker compose --env-file config/compose.defaults ps`. Trata los logs como información restringida y revísalos antes de compartirlos.
- **Falta la selección de prompt:** comprueba que exista `docs/evidencias/gate2_prompt_01.json` en la copia. Es una selección de práctica, no una credencial.
- **El archivo de resultados ya existe:** indica un nombre nuevo a `verificar_stack.py`; el programa no sobrescribe evidencias anteriores.

## Documentación y estado

| Documento | Contenido |
| --- | --- |
| [Ficha de diseño](docs/ficha_diseno_funcional.md) | Problema, alcance, arquitectura, criterios y plan provisional. |
| [Revisión cruzada](docs/verificacion_cruzada.md) | Pauta para la revisión humana del despliegue; pendiente de resultados. |
| [Bloques 38–41](docs/course_review_38_41.md) | Contraste con las consignas y pendientes académicos. |
| [Registro integral](docs/registro_integral_commit.md) | Evidencia de ejecución con componentes simulados y código identificado. |
| [Bitácora de ajustes](docs/bitacora_ajustes.md) | Fallos observados, cambios y resultados de las iteraciones. |
| [Plan](docs/work_plan.md) y [registro de trabajo](docs/work_log.md) | Decisiones, avances, pruebas y limitaciones del proyecto. |
| [README histórico](docs/readme_historico_bloques_1_41.md) | Contenido anterior, conservado como referencia de los bloques y ensayos. |

La revisión por un par está pendiente. Las pruebas técnicas no equivalen a aprobación académica. La consulta con Gemini es un recorrido separado que requiere configuración y una credencial propia; no forma parte de la demostración simulada descrita aquí.
