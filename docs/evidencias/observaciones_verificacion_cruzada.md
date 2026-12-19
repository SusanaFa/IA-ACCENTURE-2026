# Observaciones: verificación cruzada de Examia

- Repositorio: https://github.com/SusanaFa/IA-ACCENTURE-2026
- Commit revisado: `0d8cb4e` ("docs: simplify setup and record clean clone review", 2026-12-18)
- Fecha de la revisión: 2026-12-18
- Entorno: Windows 11, Docker Desktop 4.103.0 (Docker 29.10.2, Compose v5.8.1), instalado en esta misma fecha para hacer la revisión.
- Procedimiento: clon nuevo en una carpeta vacía y solo las instrucciones de `README.md` (secciones "Cómo arrancar", "Cómo comprobar que funciona" y "Cómo detener").
- **Tipo de revisión: la hizo un asistente de IA (Claude Code), no una persona.** La pauta indica que una revisión automática no se presenta como revisión humana, así que estas notas no reemplazan la revisión por un par.

## Resultado por criterio

| Criterio | Resultado | Lo observado |
| --- | --- | --- |
| VC-1 Clon limpio | **PASA** | `git clone` terminó sin errores en una carpeta nueva (166 archivos, commit `0d8cb4e`). La aplicación se construyó desde ese clon sin agregar ni modificar archivos. Al terminar, `git status` sigue limpio. |
| VC-2 Configuración documentada | **PASA** | No hizo falta definir ninguna variable, crear un `.env` ni usar una clave de Gemini. Las variables que explica el README (`EXAMIA_MODE`, `EXAMIA_PROMPT_RELEASE` y `API_URL`) son las únicas propias del proyecto en los contenedores. `config/compose.defaults` y `docs/evidencias/gate2_prompt_01.json` están en el clon. |
| VC-3 Arranque con un comando | **PASA** | `docker compose --env-file config/compose.defaults up -d --build --wait` terminó con código 0 en unos 3 minutos (primera construcción, con descarga de imágenes). Construyó `examia-api:0.2` y `examia-interface:0.2`, y ambos contenedores terminaron en estado `Healthy`. Los puertos 18000 y 18080 estaban libres antes de empezar. |
| VC-4 Servicios sanos y alcanzables | **PASA** | `docker compose ... ps` muestra `api` e `interface` como `Up (healthy)`, publicados solo en `127.0.0.1`. `GET /health` devuelve 200 `{"status":"ok"}`. `/docs` devuelve 200. La interfaz `http://127.0.0.1:18080` devuelve 200. La API expone exactamente las 4 rutas del README: `GET /health`, `GET /rules/{topic}`, `GET /periods/{year}/{month}` y `POST /queries`. |
| VC-5 Comportamiento verificable | **PASA** | Se envió «¿Qué exige la firma?» a `POST /queries` de la interfaz (18080), que es la misma petición que hace el botón Consultar. Respuesta HTTP 200 con `"mode": "simulated"` y `"sources"` con `02_firma.txt`. El texto coincide con la regla de negocio del README: la firma es requisito para cobrar y pagar, y no hay que esperar la liberación. La prueba se hizo por HTTP y no con clic en un navegador. |
| VC-6 Secretos y apagado | **PASA** (con el límite de la pauta) | Apagado: `docker compose ... down` terminó con código 0 y eliminó los contenedores y la red. Después, `ps` aparece vacío y los puertos 18000 y 18080 ya no responden. Secretos: no se encontraron `.env` ni cadenas con formato de clave de Gemini (`AIza…`) en los archivos versionados, en el historial de git ni en el sistema de archivos de las dos imágenes (solo están los certificados públicos de CA del sistema base). Ningún contenedor tiene variables `GEMINI*` y el historial de capas no menciona Gemini. Como dice la pauta, esta revisión limitada no demuestra que no haya secretos en ninguna parte de la imagen. |

## Hallazgos y sugerencias

No hay criterios con resultado FALLA. Observaciones menores, ninguna bloqueante:

1. **Fuente duplicada:** en la respuesta de VC-5, `sources` trae `02_firma.txt` dos veces. Conviene quitar los duplicados antes de devolver la lista.
2. **Valores de `topic` no documentados:** `GET /rules/{topic}` solo acepta `signature`, `monthly_assignment` y `rejected_exam`, y `GET /rules/firma` devuelve 404. Sería útil listar esos valores en el README o en `/docs`.
3. **Requisitos en Windows:** en "Requisitos" convendría enlazar la instalación de Docker Desktop y avisar que en Windows necesita WSL 2, con la "Plataforma de máquina virtual" activada y un reinicio del equipo. En el equipo de revisión eso fue necesario antes del primer paso.
4. **PATH de Docker:** después de instalar Docker Desktop, una terminal que ya estaba abierta no reconoce `docker` hasta que se abre una nueva. El README podría mencionarlo en "Problemas frecuentes".

No se ejecutaron las pruebas automatizadas opcionales (`pytest` y `verificar_stack.py`) porque no forman parte de los criterios VC-1 a VC-6.
