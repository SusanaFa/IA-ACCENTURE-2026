# Examia — borrador de presentación ejecutiva

Contenido propuesto para cinco diapositivas. Debe pasarse a una herramienta de presentaciones y ensayarse; no constituye una presentación visual terminada ni acredita la defensa.

## 1. El problema y la propuesta

**Apoyar la conciliación mensual de exámenes con revisión humana**

- Reunir información y explicar resultados para facilitar la revisión.
- Mantener las reglas confirmadas y los cálculos en lógica explícita.
- Reservar las decisiones financieras a las personas responsables.

**Al presentar:** No se han medido aún el ahorro de tiempo ni el costo actual. La demostración utiliza datos ficticios.

## 2. Cómo funciona el prototipo

**Interfaz → API → recuperación de información → respuesta con fuentes**

- La demostración local usa un recuperador por temas y un modelo simulado.
- Existe un recorrido RAG separado con Chroma y Gemini, ensayado con documentación ficticia.
- Las reglas y el período mensual se consultan mediante funciones explícitas.

**Al presentar:** El modo simulado no consulta Gemini y no demuestra su funcionamiento dentro de Compose.

## 3. Reglas, riesgos y límites

**La firma es requisito para cobrar y pagar; no hace falta esperar la liberación.**

- La imputación mensual y el tratamiento de exámenes rechazados siguen sin definir.
- Las comprobaciones de citas, cifras e instrucciones maliciosas son parciales.
- El prototipo no está preparado para datos reales ni ejecuta cobros o pagos.

**Al presentar:** Una cita o una cifra presente en la fuente no garantizan por sí solas que la respuesta sea correcta. La regla confirmada tampoco define el orden entre firma y liberación.

## 4. Demostración propuesta

**Una consulta ficticia, su fuente y una validación de entrada**

1. Mostrar los servicios y abrir la interfaz.
2. Consultar la regla de firma e identificar la fuente y el modo simulado.
3. Mostrar un período bisiesto y una regla pendiente mediante la API.
4. Enviar una entrada inválida y mostrar la respuesta de validación.

**Al presentar:** La secuencia debe ensayarse con la versión definitiva y contar con un respaldo. Véase [defensa.md](defensa.md).

## 5. Estado y próximos pasos

**Base técnica para aprendizaje, con límites y evidencias documentados**

- Revisar los resultados locales: 180 pruebas y ocho escenarios de matriz aprobados.
- Realizar la transferencia y la revisión por una persona.
- Confirmar las reglas pendientes y diseñar controles antes de usar datos reales.

**Al presentar:** No se ha asignado una calificación ni una aprobación académica. El estado detallado está en [gate3_plan.md](gate3_plan.md).
