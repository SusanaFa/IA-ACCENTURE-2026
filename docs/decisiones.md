# Decisiones de arquitectura — Examia

Estas decisiones describen el prototipo de aprendizaje y deben revisarse antes de usar información real.

## D-01 — Reglas financieras explícitas

- **Estado:** aceptada para el prototipo.
- **Contexto:** la imputación y los exámenes rechazados aún no tienen una regla confirmada.
- **Decisión:** mantener reglas y cálculos fuera de la generación de texto y requerir revisión humana.
- **Alternativa:** permitir que el modelo deduzca reglas; se descarta porque podría presentar suposiciones como decisiones financieras.
- **Costo:** el alcance sigue incompleto hasta confirmar las reglas; véase LIM-01.

## D-02 — RAG con Chroma para consultas reales de práctica

- **Estado:** implementada para el corpus ficticio y ensayada fuera de la composición.
- **Contexto:** las respuestas deben poder contrastarse con documentos conocidos.
- **Decisión:** recuperar fragmentos de un índice persistente y mostrar fuentes.
- **Alternativa:** confiar solo en la memoria del modelo; se descarta por falta de trazabilidad.
- **Costo:** la cita y la búsqueda no garantizan sustento semántico; véase LIM-02.

## D-03 — Modo simulado explícito en Compose

- **Estado:** implementada para demostración.
- **Contexto:** el recorrido integral debe poder repetirse sin credenciales ni cargos.
- **Decisión:** seleccionar explícitamente un recuperador por temas y un modelo simulado; no se activa automáticamente como respaldo de Gemini.
- **Alternativa:** depender siempre de un proveedor externo; se evita para los escenarios repetibles del curso.
- **Costo:** las respuestas simuladas no demuestran el comportamiento de Gemini; véase LIM-03.

## D-04 — API local y dos contenedores

- **Estado:** implementada para práctica.
- **Contexto:** otra persona necesita acceder a la interfaz y a contratos HTTP documentados.
- **Decisión:** exponer FastAPI y una interfaz separada, con Compose y publicación local.
- **Alternativa:** ejecutar solo scripts Python; resulta menos representativo del recorrido entre servicios.
- **Costo:** no hay autenticación ni controles de producción; véase LIM-04.

## D-05 — Revisión humana de prompt y decisiones

- **Estado:** implementada como pausa local de práctica, no como autorización de producción.
- **Contexto:** los cambios de instrucciones y las decisiones económicas requieren supervisión.
- **Decisión:** usar selección local de prompt con huella y mantener las decisiones financieras en manos de personas.
- **Alternativa:** aprobar automáticamente; se descarta para acciones de impacto.
- **Costo:** la selección local es falsificable y no autentica a la persona; véase LIM-05.

## D-06 — Documentación de API desde ejemplos ejecutados

- **Estado:** prototipo generado localmente en memoria.
- **Contexto:** los ejemplos escritos a mano pueden divergir del servicio.
- **Decisión:** generar `docs/api.md` con respuestas ficticias de TestClient y mantener OpenAPI como contrato de rutas.
- **Alternativa:** mantener ejemplos totalmente manuales; requiere una revisión adicional para detectar divergencias.
- **Costo:** la fotografía debe regenerarse en un archivo nuevo y revisarse cuando cambie el contrato; véase LIM-06.
