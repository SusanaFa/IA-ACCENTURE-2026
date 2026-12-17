# Revisión de latencia y costo del ensayo RAG

## Evidencia y alcance

La ejecución `docs/evidencias/rag_trial_02.jsonl` incluye una indexación y ocho consultas con datos de práctica. El índice tardó 2,04 segundos y el tiempo total medio de las consultas fue 1,63 segundos. La recuperación incluye el embedding de cada consulta y la búsqueda; no se midieron por separado. Son mediciones de una corrida y no una garantía de rendimiento.

La traza registra 2.941 tokens de entrada y 649 tokens de salida de generación en las ocho consultas. No registra los tokens consumidos al generar embeddings para los fragmentos ni para las consultas. Tampoco registra tarifas ni confirma cargos facturados.

## Estimación parcial de generación

Consultada el 17 de diciembre de 2026, la [tabla de precios de Gemini API](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-flash-lite) muestra, para el nivel de pago estándar de `gemini-3.1-flash-lite`, USD 0,25 por millón de tokens de entrada de texto y USD 1,50 por millón de tokens de salida, incluidos tokens de razonamiento. Bajo esas tarifas, aplicadas solo a los conteos registrados:

`(2941 × 0,25 + 649 × 1,50) / 1.000.000 = USD 0,00170875`

Es una estimación parcial de las ocho respuestas, no una factura ni una confirmación del cargo. No acredita qué tarifa o nivel se aplicó a la cuenta; no añade componentes que no aparezcan en la traza. La página ofrece modalidades con tarifas distintas y estas pueden cambiar.

La [tarifa publicada para `gemini-embedding-001`](https://ai.google.dev/gemini-api/docs/pricing#gemini-embedding) es USD 0,15 por millón de tokens de entrada en el nivel de pago estándar. Sin embargo, no se registró el número de tokens de embeddings, por lo que **no se puede calcular el costo total del RAG** con la evidencia de esta corrida. Tampoco se incluye el costo de otras pruebas o de la réplica del bloque 25.

## Pendiente

Para una medición más completa, instrumentar o contar los tokens de embeddings de indexación y de cada consulta, conservar los conteos y tarifas aplicables y revisar el resultado contra la facturación del proveedor. No inferir un costo total a partir de caracteres o convertir la ausencia de datos en cero.
