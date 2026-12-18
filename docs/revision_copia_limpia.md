# Comprobación técnica desde una copia limpia

El 18 de diciembre de 2026 se clonó el repositorio remoto en `C:\Users\DELL\AppData\Local\Temp\examia_revision_2cd775350c`, desde `main` en el commit `e6636a5`. El clon comenzó sin cambios y no incluyó los cambios locales posteriores del README ni de la pauta de revisión.

Se construyeron las dos imágenes desde esa copia con etiquetas exclusivas. Se usó un archivo adicional `compose.review.yaml` en el clon para cambiar solo los nombres de las imágenes, y un proyecto Compose propio, evitando alterar etiquetas o servicios previos. Ambos contenedores arrancaron y alcanzaron `healthy`; el ejecutor del clon obtuvo 15/15 escenarios ficticios, y los contenedores y la red de esa prueba se detuvieron. La evidencia es `docs/evidencias/revision_limpia_01.jsonl`.

El cliente HTTP de la primera corrida utilizó el entorno Python ya existente del proyecto original mientras se instalaba el nuevo. Después terminó la instalación de `requirements.txt` en un entorno virtual nuevo: `pip check` no informó conflictos y la suite completa obtuvo **155 pruebas aprobadas y 8 advertencias**. Se repitieron los escenarios con ese nuevo cliente y se obtuvo **15/15**; evidencia `docs/evidencias/revision_limpia_02.jsonl`. Los contenedores y la red exclusivos se detuvieron al finalizar.

La copia conserva el archivo auxiliar de revisión, el entorno nuevo y las evidencias locales; los archivos versionados no se modificaron. La construcción usó etiquetas propias y un archivo Compose adicional, por lo que no fue una reproducción literal de cada comando del README. Algunas dependencias transitivas resueltas difieren de las del entorno anterior; la prueba no garantiza reconstrucciones idénticas en el futuro.

La ejecución usa recuperación y modelo simulados y no consulta Gemini ni procesa datos reales. No constituye una revisión por un par ni la autorrevisión diferida de la actividad académica; ambas siguen pendientes según corresponda.
