# Verificación cruzada de la composición

Estado: pendiente. No se ha realizado una revisión por un par ni una autorrevisión diferida desde un clon limpio. El curso exige esperar al menos un día antes de la autorrevisión, si no hay un par disponible. No se presenta una revisión automática como revisión humana.

## Comprobación comunicada por la usuaria

El 18 de diciembre de 2026, la usuaria informó que la aplicación respondió como esperaba y pudo detener Docker con el comando indicado. Compartió capturas de `/health` con `{"status":"ok"}`, de la documentación de la API y de la interfaz con una consulta de firma que muestra la fuente `02_firma.txt` y el modo `simulated`.

La usuaria confirmó después que la copia está en `/c/Users/DELL/Desktop/examia-revision-final` y que su commit es `68984ac`. La salida compartida no contiene líneas de `git status --short`; no se dispone de una captura separada del estado inicial. Esta evidencia confirma los comportamientos visibles y el apagado comunicado. Quedan por confirmar el resultado de salud de ambos contenedores y si se cumplieron las condiciones de una autorrevisión diferida. No se ha informado una inspección de secretos. La comprobación de la usuaria no se presenta como transferencia a otra persona ni como revisión por un par.

## Referencia recibida con asistencia de IA

La usuaria compartió una revisión realizada desde un clon limpio del commit `0d8cb4e`, el 18 de diciembre de 2026, en Windows 11 con Docker Desktop 4.103.0. El [detalle adjunto](evidencias/observaciones_verificacion_cruzada.md) señala que la realizó Claude Code, no una persona, y reporta PASA en VC-1 a VC-6. Debe tratarse como **referencia y no como revisión por un par**. Esos resultados fueron informados por el asistente revisor y no se reprodujeron aquí.

Sobre VC-6, el detalle describe las búsquedas que informó haber realizado en archivos versionados, historial y rutas de las imágenes, e indica que la inspección tiene límites. No se han reproducido aquí esas búsquedas y no se acredita la ausencia general de secretos.

Observaciones recibidas y tratamiento:

- **Fuentes repetidas:** se decidió mostrar cada nombre una sola vez en la respuesta de la API, manteniendo los identificadores de fragmentos internos; el cambio requiere sus propias verificaciones.
- **Claves de reglas:** se añadieron `signature`, `monthly_assignment` y `rejected_exam` al README.
- **Instalación en Windows:** se enlazó la documentación oficial y se aclaró que WSL 2 es habitual, que existen otras configuraciones y que se reinicie si el instalador lo solicita. Si el comando no se reconoce, se recomienda abrir una terminal nueva.

Esta referencia no completa la pauta humana siguiente ni constituye aprobación académica.

Revisor: pendiente de identificar.

Repositorio y commit revisados: pendientes.

Fecha: pendiente. Procedimiento: seguir únicamente `README.md` desde un clon limpio.

## Resultado por criterio

- VC-1 (clon limpio): pendiente de ejecución y evidencia.
- VC-2 (configuración documentada): pendiente de ejecución y evidencia.
- VC-3 (arranque con un comando): pendiente de ejecución y evidencia.
- VC-4 (servicios sanos y alcanzables): pendiente de ejecución y evidencia.
- VC-5 (comportamiento verificable): pendiente de ejecución y evidencia.
- VC-6 (secretos y apagado): pendiente de ejecución y evidencia. La revisión limitada de archivos no demuestra ausencia de secretos en toda la imagen.

## Hallazgos

Pendientes de la revisión. Cada criterio con resultado FALLA debe tener un hallazgo asociado y una decisión explicada; si no hay hallazgos, la persona revisora debe indicarlo expresamente.
