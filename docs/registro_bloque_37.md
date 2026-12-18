# Verificación local de la imagen — bloque 37

Fecha: 2026-12-18. Imagen local: `examia:0.1`, identificador `sha256:95676ebe4b570fc500b2724a85606aebf9c039889d5da596b016c3c71b12fd16`. Docker: 29.7.2. La usuaria autorizó la ejecución final con datos ficticios.

El comando `python verificar_imagen.py examia:0.1` terminó con código 0 y produjo:

```text
PASA IMG-1: imagen local encontrada
PASA IMG-2: salud HTTP
PASA IMG-3: usuario no root
PASA IMG-4: sin .env ni .git en /app
PASA IMG-5: 12 casos HTTP
PASA IMG-6: estado healthy
```

El contenedor temporal se detuvo y no quedó ninguno con el prefijo del verificador. La comprobación IMG-4 se limita a dos rutas en `/app`; no demuestra que toda la imagen carezca de secretos. Los 12 casos no incluyen una consulta RAG exitosa ni llamadas a Gemini. La imagen se construyó sin fijar el digest de la base ni todas las dependencias transitivas, por lo que una reconstrucción posterior puede diferir. No se ha publicado la imagen ni se autoriza su uso con datos reales.
