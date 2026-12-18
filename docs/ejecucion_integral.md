# Preparación de la evidencia integral — bloque 41

La ejecución de interfaz → API → recuperación y modelo simulados quedó registrada en `docs/registro_ejecucion_integral.md`. El generador indica que el código tenía cambios sin confirmar; por tanto el commit previo no identifica por sí solo la versión ejecutada. `ejecutar_escenarios.py` conserva una evidencia nueva por ejecución y registra aciertos y fallos.

Después se confirmó el código en `9bb8400` y se repitieron los 15 escenarios: todos pasaron. El registro posterior es `docs/registro_integral_commit.md`; no se detectaron cambios en las rutas de código que revisa el generador. La primera evidencia se conserva sin alterar.

## Componentes y límites

- Interfaz, API y comunicación entre contenedores: ejecutados juntos localmente.
- Corpus y preguntas: ficticios. Recuperación por temas y modelo de práctica: simulados explícitamente; no demuestran recuperación semántica ni comportamiento de Gemini.
- Gemini, pagos, conciliación financiera real e información de pacientes: no se ejecutan en esta prueba.

## Qué falta

La reproducción técnica desde un clon remoto se documenta en `docs/revision_copia_limpia.md`: 155 pruebas y 15 escenarios aprobados en un entorno nuevo, con etiquetas separadas para las imágenes. Falta completar la revisión humana o cruzada. La ejecución no equivale a aprobación académica.
