# Matriz de pruebas de Examia — bloque 42

La matriz ejecutable está en `matriz_pruebas.py`. Sus expectativas se formularon a partir de la ficha y del contrato de la API; utiliza datos ficticios y no contacta a Gemini. La huella de la matriz se calcula a partir de sus escenarios para detectar registros desactualizados.

| ID | Tipo | Comprobación | Requisitos |
| --- | --- | --- | --- |
| MP-01 | Válido | Consultar regla de firma. | RF-01, RF-04 |
| MP-02 | Válido | Consultar febrero de año bisiesto. | RF-02, RF-04 |
| MP-03 | Válido | Consultar firma en modo simulado y recibir fuente. | RF-03, RF-04 |
| MP-04 | Inválido | Regla desconocida devuelve 404. | RF-01, RF-04 |
| MP-05 | Inválido | Pregunta de espacios devuelve 422. | RF-03, RNF-01 |
| MP-06 | Borde | Pregunta de 501 caracteres devuelve 422. | RF-03, RNF-01 |
| MP-07 | Borde | Pregunta sin contexto de 500 caracteres solicita revisión. | RF-03, RNF-01 |
| MP-08 | Borde | Febrero no bisiesto termina el día 28. | RF-02, RF-04 |

El 18 de diciembre de 2026 se ejecutaron los ocho casos en memoria con el modelo simulado: 8/8. Los resultados y la huella se guardaron en [matriz_42_01.json](evidencias/matriz_42_01.json); `verificar_matriz.py` confirmó la estructura y el registro. RF-05 corresponde al contenedor y no está cubierto por esta matriz: se comprobó por separado con una composición temporal reconstruida, en la que la API y la interfaz estuvieron sanas y pasaron los 15 escenarios del verificador de ejecución dos veces. `verificar_matriz_defectos.py` introdujo dos defectos por separado en copias temporales: el límite de 501 caracteres fue detectado por MP-06 y la ausencia de recorte de espacios por MP-05. Esto no demuestra cobertura completa.
