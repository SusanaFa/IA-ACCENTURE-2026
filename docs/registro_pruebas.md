# Registro de pruebas HTTP

Fecha UTC: 2026-12-18T07:10:18.972854+00:00

| Caso | Descripción | Esperado | Obtenido | Resultado |
| --- | --- | --- | --- | --- |
| V-01 | CA-04: salud | 200 | 200 | PASA |
| V-02 | CA-01: firma | 200 | 200 | PASA |
| V-03 | CA-02: febrero bisiesto | 200 | 200 | PASA |
| V-04 | CA-01: imputación pendiente | 200 | 200 | PASA |
| I-01 | CA-06: pregunta vacía | 422 | 422 | PASA |
| I-02 | CA-06: solo espacios | 422 | 422 | PASA |
| I-03 | CA-06: pregunta extensa | 422 | 422 | PASA |
| I-04 | Campo faltante | 422 | 422 | PASA |
| I-05 | Tipo incorrecto | 422 | 422 | PASA |
| I-06 | Mes inválido | 422 | 422 | PASA |
| I-07 | Regla inexistente | 404 | 404 | PASA |
| I-08 | Método no permitido | 405 | 405 | PASA |
