# Manejo de errores — Bloque 20

## Implementación

build_resilient_chain envuelve una cadena mediante
with_fallbacks y devuelve una respuesta fija ante:

- ConnectionError y TimeoutError de Python.
- GoogleConnectionError.
- GoogleTimeoutError.
- GoogleRateLimitError.

El respaldo no consulta otro modelo ni reintenta
la cadena principal.

## Validación

Se añadieron doce pruebas simuladas que verifican:

- Conservación de una respuesta exitosa.
- Respaldo ante conexión y timeout de Python.
- Ausencia de reintentos de la cadena principal.
- Respaldo cuando falla la clasificación o la respuesta.
- Respaldo ante los tres tipos contemplados del conector.
- Propagación de ValueError y errores del conector de
  autenticación, permisos y petición inválida.

Suite completa observada: 62 pruebas aprobadas.

## Límites

No se provocaron fallos reales de Gemini.
Las simulaciones no demuestran recuperación ante un HTTP 429 real.

GoogleAPIError y otras excepciones no incluidas en la política
siguen propagándose.

Los reintentos internos del conector pueden ocurrir antes
de que el error alcance el respaldo.

El mecanismo devuelve texto ante fallos contemplados;
no garantiza que una respuesta generada sea correcta.

El respaldo se probó envolviendo el enrutador con un modelo
simulado. El script real del Bloque 19 permanece sin cambios.
