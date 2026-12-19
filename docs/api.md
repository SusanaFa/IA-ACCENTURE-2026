# Ejemplos de la API de Examia

Generado en UTC: 2026-12-18T18:43:01.468179+00:00. Ejecutados con TestClient en memoria, datos ficticios y modo simulado; no se llamó a Gemini. Son una fotografía de la ejecución, no una garantía de comportamiento futuro.

## GET /health

Respuesta HTTP 200:

```json
{
  "status": "ok"
}
```

## GET /rules/signature

Respuesta HTTP 200:

```json
{
  "topic": "signature",
  "rule": "La firma del examen es requisito para el cobro al centro y el pago al médico; no es necesario esperar su liberación."
}
```

## GET /rules/unknown

Respuesta HTTP 404:

```json
{
  "code": "http_404",
  "message": "Solicitud no disponible."
}
```

## GET /periods/2024/2

Respuesta HTTP 200:

```json
{
  "year": 2024,
  "month": 2,
  "period": "2024-02-01 a 2024-02-29"
}
```

## POST /queries

Petición:

```json
{
  "question": "¿Qué exige la firma?"
}
```

Respuesta HTTP 200:

```json
{
  "answer": "Firma del examen\n\nLa firma del examen es un requisito para cobrar al centro y pagar al médico. Para cobrar al centro o pagar al médico no es necesario esperar la liberación del examen. La regla confirmada no define si la liberación ocurre antes o después de la firma. [02_firma.txt]",
  "sources": [
    "02_firma.txt"
  ],
  "trace_id": "<identificador variable>",
  "mode": "simulated"
}
```

## POST /queries

Petición:

```json
{
  "question": ""
}
```

Respuesta HTTP 422:

```json
{
  "code": "invalid_input",
  "message": "Entrada inválida."
}
```

`GET /rules/{topic}` acepta `signature`, `monthly_assignment` y `rejected_exam`. Los errores no reproducen deliberadamente el cuerpo recibido. La API local no tiene autenticación.
