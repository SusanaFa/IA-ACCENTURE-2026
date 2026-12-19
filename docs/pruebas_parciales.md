# Plan de pruebas parciales — bloque 39

Todas usan datos ficticios, sin Docker, red ni proveedor. `python verificar_defectos.py` introduce cada cambio en una copia temporal aislada y ejecuta su prueba: los cuatro dieron código 1 de pytest y fueron detectados el 18 de diciembre de 2026.

| Componente | Entrada | Salida / contrato | Doble | Archivo | Defecto previsto | Detectado |
| --- | --- | --- | --- | --- | --- | --- |
| Recuperación simulada | Pregunta | Documentos con texto y fuente | Corpus ficticio | `tests/parciales/test_practice_index.py` | Quitar fuente del documento | Sí |
| Modelo simulado | Prompt con fragmentos | Texto con fuente | Documento ficticio | `tests/parciales/test_practice_model.py` | Omitir fuente de respuesta | Sí |
| Selección de modo | Modo y selección revisada | Resultado con modo explícito | Variables fijadas por pytest | `tests/parciales/test_practice_mode.py` | Alterar nombre del modo simulado | Sí |
| Reglas y períodos | Tema o año y mes | Texto o ausencia conocida | Datos ficticios | `tests/parciales/test_practice_rules.py` | Cambiar fin de febrero bisiesto | Sí |

Prueba de desarrollo posterior: 13 pruebas parciales aprobadas y cinco reglas del autochequeo adaptado `verificar_parciales.py` aprobadas. PAR-5 lee la declaración de la tabla y no reejecuta los defectos; el análisis de aislamiento es limitado. Los cuatro defectos se habían probado por separado en copias; no se afirma cobertura completa de todos los componentes del proyecto.
