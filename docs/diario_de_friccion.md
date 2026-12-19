# Diario de fricción — documentación de Examia

Estos hallazgos provienen de la referencia de revisión realizada por Claude Code sobre `0d8cb4e`, no de una prueba de transferencia por una persona. El detalle está en `docs/evidencias/observaciones_verificacion_cruzada.md`.

| ID | Fricción observada | Tratamiento | Estado |
| --- | --- | --- | --- |
| F-01 | La respuesta HTTP repetía el mismo nombre de fuente. | Se elimina el duplicado en la presentación y se conservan los fragmentos internos. | Pruebas de desarrollo; falta validación final. |
| F-02 | La referencia de API no enumeraba las claves de reglas. | Se listaron en el README y en `docs/api.md`. | Documentado; falta revisión de una persona. |
| F-03 | La guía no orientaba la instalación de Docker en Windows ni el caso de una terminal antigua. | Se añadió orientación y enlace oficial, sin afirmar que WSL 2 sea la única opción. | Documentado; falta revisión de una persona. |

No se ha replicado el ejercicio del curso de un proyecto deliberadamente mal documentado ni se han inventado fricciones o tiempos de una persona revisora.
