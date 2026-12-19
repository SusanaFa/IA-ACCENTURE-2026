# Defensa de Examia — borrador para preparar Gate 3

Guion provisional de ocho minutos. Las duraciones son una propuesta y deben comprobarse en voz alta; no existe aún un ensayo cronometrado ni una presentación ejecutiva terminada. El [contenido propuesto para las diapositivas](presentacion_gate3.md) está preparado para trasladarlo a una presentación visual.

## 1. Problema (1,5 minutos)

La conciliación mensual de exámenes requiere reunir y revisar información para explicar diferencias y preparar resúmenes. El costo actual y el tiempo de trabajo no se han medido. Examia busca apoyar esa revisión con información trazable y dejar las decisiones financieras a una persona. El alcance que se demuestra usa documentos ficticios; todavía no lee reportes reales ni ejecuta cobros o pagos.

## 2. Arquitectura (2 minutos)

La interfaz y la API se ejecutan como servicios separados. Para la demostración se selecciona de forma expresa un recuperador por temas y un modelo simulado; esta opción no llama a Gemini. Existe por separado un recorrido de RAG con Chroma y Gemini ensayado con un corpus ficticio. La API valida entradas, muestra las fuentes recuperadas y usa funciones explícitas para consultar reglas y límites de un mes. Las decisiones D-01 a D-06 y sus costos están en `docs/decisiones.md`.

## 3. Riesgos y límites (2 minutos)

La firma es requisito para cobrar y pagar sin esperar la liberación; el orden entre firma y liberación no está definido por esa regla. La imputación mensual y el tratamiento de rechazados permanecen pendientes. Las defensas de citas, cifras e inyección son parciales: una fuente citada o un número presente no demuestran que toda la respuesta sea correcta. No existe autenticación ni revisión de seguridad completa para datos reales. El prompt seleccionado localmente puede falsificarse. Las limitaciones y riesgos están en `docs/limitaciones.md` y `docs/matriz_riesgos_verificada.md`.

## 4. Demo (2 minutos)

1. Mostrar el estado de los dos servicios y abrir la interfaz local.
2. Consultar una regla de firma con datos ficticios; señalar la fuente y el modo simulado.
3. Mostrar un período bisiesto y una regla pendiente por la API.
4. Enviar una entrada inválida y mostrar el código de error.
5. Explicar que los escenarios y pruebas son evidencia de práctica, no autorización de pagos.

## 5. Cierre (0,5 minutos)

El resultado es una base técnica para consultar y explicar información ficticia, con evidencia de pruebas y límites conocidos. Los siguientes pasos son completar la revisión humana, confirmar reglas y diseñar controles de seguridad antes de considerar datos reales. La aprobación académica y la decisión de uso corresponden a las personas responsables.

## Diapositivas propuestas

| N.º | Parte | Mensaje principal |
| --- | --- | --- |
| 1 | Problema | Conciliación con revisión humana y datos ficticios. |
| 2 | Arquitectura | Interfaz, API, modo simulado y recorrido RAG separado. |
| 3 | Riesgos y límites | Reglas pendientes, fundamentación parcial y controles de producción pendientes. |
| 4 | Demo | Consulta con fuente, período y validación de errores. |
| 5 | Cierre | Qué está probado y qué requiere decisión humana. |
