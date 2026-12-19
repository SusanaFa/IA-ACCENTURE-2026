# Limitaciones conocidas — Examia

Los identificadores de riesgo corresponden a `docs/matriz_riesgos_verificada.md`. Sus puntuaciones y decisiones para uso real no se han confirmado.

| ID | Limitación | Efecto | Decisión actual | Origen | Riesgo |
| --- | --- | --- | --- | --- | --- |
| LIM-01 | Imputación mensual y rechazados sin regla confirmada. | No puede realizarse conciliación financiera completa. | Mantener pendiente y solicitar revisión humana. | `docs/ficha_diseno_funcional.md` | R-05 |
| LIM-02 | La cita y la comparación de cifras no comprenden unidades ni significado. | Puede pasar una afirmación incorrecta con fuente y número válidos. | Revisión humana; no habilitar decisiones reales. | `src/grounding_review.py` | R-02 |
| LIM-03 | Compose usa un modelo y recuperación simulados. | La demostración no valida Gemini ni búsqueda semántica. | Declarar el modo; comprobar proveedor por separado. | `servicio/practice.py` | R-06 |
| LIM-04 | La aplicación y sus registros no cuentan con controles de producción verificados. | Pueden exponerse datos o acciones si se despliega sin rediseño. | Solo datos ficticios y uso local. | `docs/gate2_review.md` | R-03 |
| LIM-05 | La selección de prompt es un archivo local falsificable. | No identifica ni autentica a quien aprueba. | Requerir controles de identidad y auditoría antes de producción. | `src/prompt_review.py` | R-04 |
| LIM-06 | Los ejemplos de API son una fotografía del código local. | Pueden quedar desactualizados al cambiar la aplicación. | Regenerar en un archivo nuevo y contrastar con el contrato. | `generar_api_md.py` | R-02 |
| LIM-07 | El costo de embeddings no se registró. | No puede estimarse el costo total de RAG. | Informar costo parcial y revisarlo con mediciones futuras. | `docs/rag_cost_review.md` | R-07 |
| LIM-08 | Los filtros de inyección son heurísticos. | Variantes pueden evadir el filtro o bloquear texto legítimo. | Mantener revisión humana y pruebas con sondas ficticias. | `src/rag_observability.py` | R-01 |
