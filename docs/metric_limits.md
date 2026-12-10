# Límites de la métrica de evaluación

## Qué mide

Precisión, recall y F1 miden coincidencia exacta de tokens entre una
respuesta y una referencia, después de normalizar ambos textos y
contando las repeticiones mediante Counter.

No miden directamente verdad, significado, suficiencia operativa
ni autorización de cobros o pagos.

## Modos de falla conocidos

- **Paráfrasis correctas puntúan bajo.**
  case_11 obtuvo F1 de 21,4 %, aunque explica correctamente que falta
  información para afirmar que un examen no está firmado.

- **Una respuesta completa puede usar palabras diferentes.**
  case_01 obtuvo F1 de 50,0 % y conserva íntegramente el requisito
  de firma para cobrar. El porcentaje no expresa corrección parcial.

- **El número no identifica el tipo de problema.**
  case_14 evita responder directamente e introduce políticas no
  proporcionadas. case_16 omite revisar pagos y menciona cobertura
  o facturación. La lectura permite distinguir ambos problemas.

- **El alcance de una afirmación requiere interpretación.**
  En case_10, “no corresponde pagar” se aceptó como una conclusión
  condicionada a la falta de regla, no como una prohibición definitiva.
  La métrica no determina por sí sola esa distinción.

- **Una referencia puede exigir contexto ausente de la pregunta.**
  En case_19 se esperaba que la IA explicara hallazgos y preparara
  resúmenes, pero la pregunta no indicó explícitamente ese rol.
  El desacuerdo no puede atribuirse exclusivamente al modelo.

Estas observaciones proceden de la
[revisión manual](manual_review.md). La muestra no demuestra por sí
sola todas las limitaciones posibles, como errores en fechas o cifras.

## Muestra revisada

Se revisaron 10 de 20 respuestas reales de gemini-3.1-flash-lite:
los cinco casos con menor F1 y los cinco con mayor F1.

La revisión aplicó corrección factual, completitud y contradicción,
con justificación y reservas cuando correspondía.

Las preguntas proporcionan reglas o escenarios del prototipo.
La evaluación comprueba respuestas a esos antecedentes; no demuestra
conocimiento independiente del negocio ni capacidad de conciliación.

La muestra es pequeña, dirigida y contiene casos relacionados.
Sus resultados no estiman la calidad general del modelo.
Las referencias y respuestas originales se conservaron.

## Recomendación de uso

Usar estas métricas para describir coincidencia léxica y orientar la
revisión de resultados bajo condiciones comparables; revisar siempre
el contenido y la suficiencia del contexto antes de tomar decisiones
sobre cobros, pagos, firma, fechas o eliminación de registros.
