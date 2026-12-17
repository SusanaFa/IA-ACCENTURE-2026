# Registro y filtro del contexto RAG — bloque 31

`answer_question` asigna un identificador aleatorio por consulta y emite eventos `started`, `completed`, `failed` o `no_usable_context`. En la finalización incluye duración y tokens de generación cuando el proveedor los informa; el costo total y los tokens de embeddings no se calculan automáticamente. Los eventos no incluyen pregunta, respuesta, texto recuperado ni mensaje de excepción.

Por defecto se usa el registrador Python `examia.rag`; para visualizar eventos hay que configurar un destino explícito. Por ejemplo, una aplicación puede llamar a `configure_logging(sys.stdout)` antes de ejecutar la consulta. El destino, su protección y su retención corresponden al entorno que integra el prototipo; no existe un archivo de auditoría persistente configurado por defecto. El ensayo RAG anterior guarda entradas y salidas ficticias por separado: no usarlo con datos reales.

Antes de crear el prompt, `filter_context` excluye fragmentos que coincidan con algunos patrones de instrucciones maliciosas en español e inglés. Si no queda contexto, el flujo no consulta al modelo y solicita revisión humana. El filtro es heurístico, puede pasar ataques distintos o rechazar texto legítimo y no constituye una protección completa contra inyección. No se prueba aquí una defensa frente a todos los formatos, idiomas o ataques; no usar datos reales sin controles y revisión adicionales.

Las pruebas locales usan documentos y modelos simulados para comprobar identificador compartido, conteos, ausencia de contenido en eventos, fallos y bloqueo de un patrón. No son evidencia de una ejecución real ni de seguridad integral.
