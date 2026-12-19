# Ficha de Diseño Funcional — Examia

## 1. Problema de negocio

Quienes concilian mensualmente exámenes necesitan revisar información de distintas fuentes para explicar diferencias y preparar resúmenes para revisión humana. La carga de trabajo y el costo actual no se han medido: quedan pendientes de estimación con una muestra y no se presentan cifras inventadas. Se busca facilitar consultas sobre reglas confirmadas y dejar identificados los casos que requieren una decisión humana. El alcance de este ejercicio utiliza datos ficticios.

## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

- RF-01: consultar una regla conocida y distinguir los asuntos pendientes de definición.
- RF-02: obtener el primer y último día de un mes indicado.
- RF-03: consultar el corpus ficticio mediante recuperación y mostrar fuentes o solicitar revisión.
- RF-04: exponer el servicio de práctica mediante HTTP documentado.
- RF-05: empaquetar el servicio para ejecución reproducible en un contenedor.
- RF-06: leer reportes reales y ejecutar conciliación financiera automática.
- RF-07: aprobar y ejecutar pagos o cobros.

### Requerimientos no funcionales

- RNF-01: rechazar preguntas de menos de 3 o más de 500 caracteres después de recortar espacios.
- RNF-02: las respuestas de error HTTP de los casos preparados no reproducen el valor enviado ni el texto de una excepción.
- RNF-03: registrar al menos 3 casos válidos y 5 inválidos, incluyendo 404, 405 y 422, en pruebas locales.

### Alcance

Imprescindible: RF-01, RF-02, RF-03, RF-04, RF-05. El empaquetado de práctica se implementó y probó localmente; la reconstrucción exacta en el futuro no está garantizada.

Deseable: ninguno por ahora.

Fuera de alcance: RF-06 y RF-07, porque requieren datos, reglas y autorizaciones que no están disponibles y suponen acciones financieras reales.

## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

- Modelo: Gemini configurable para explicar el corpus ficticio; no decide pagos ni cálculos.
- Vector store: Chroma persistente de práctica con documentos ficticios; no es almacenamiento anonimizado.
- Orquestación: flujo RAG y herramientas de reglas y período existentes en Python; el agente clásico es un componente separado.
- Exposición: FastAPI local documenta los contratos y traduce errores; no autentica usuarios.
- Empaquetado: imágenes locales para la API y la interfaz, con Compose en modo simulado. La base y dependencias transitivas no están fijadas por huella. Las claves se entregan mediante variables de entorno, fuera del código y de la imagen.

## 4. Criterios de aceptación

- CA-01 (RF-01): GET `/rules/signature` devuelve 200 y menciona la firma; `/rules/monthly_assignment` indica que la imputación está pendiente.
- CA-02 (RF-02): GET `/periods/2024/2` devuelve 200 y el período `2024-02-01 a 2024-02-29`.
- CA-03 (RF-03): una consulta de prueba con RAG configurado devuelve una respuesta y fuentes recuperadas o solicita revisión humana; comparar con los documentos.
- CA-04 (RF-04): `/health` y `/openapi.json` responden 200 en el entorno local.
- CA-05 (RF-05): el contenedor debe iniciar y responder a `/health`; evidencia local previa en `docs/registro_bloque_37.md`, pendiente de repetición para cambios posteriores.
- CA-06 (RNF-01): POST `/queries` con pregunta vacía o de 501 caracteres devuelve 422.
- CA-07 (RNF-02): ante un error simulado con un marcador ficticio, el cuerpo HTTP no contiene ese marcador.
- CA-08 (RNF-03): la tabla incluye al menos 3 válidos, 5 inválidos y respuestas 404, 405 y 422; ejecutar desde dos clientes.

## 5. Plan de construcción por hitos

Las horas disponibles y el costo de conciliación real todavía no fueron proporcionados. Las siguientes horas son una **estimación provisional de trabajo pendiente**, no disponibilidad confirmada ni evidencia de que el alcance cabe en agenda. Margen de imprevistos y presupuesto deben confirmarse con la usuaria.

- H1 (3 h): ficha y criterios para consultas y alcance. Cubre: RF-01, RF-02. Se comprueba con: CA-01, CA-02.
- H2 (4 h): exposición local y consulta RAG de práctica. Cubre: RF-03, RF-04. Se comprueba con: CA-03, CA-04.
- H3 (4 h): empaquetado reproducible futuro. Cubre: RF-05. Se comprueba con: CA-05.
- H4 (4 h): reserva para pruebas, documentación y defensa. Cubre: RF-01, RF-02, RF-03, RF-04, RF-05. Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05, CA-06, CA-07, CA-08.

Total provisional: 15 h. Los hitos no sustituyen la revisión académica ni implican entrega completa.
