"""Expectativas de práctica definidas antes de la ejecución integral."""

SCENARIOS = [
    {"id": "E-01", "kind": "known", "question": "¿Qué exige la firma?", "status": 200, "contains": "firma", "source": "02_firma.txt"},
    {"id": "E-02", "kind": "known", "question": "¿Hay que esperar la liberación?", "status": 200, "contains": "liberación", "source": "02_firma.txt"},
    {"id": "E-03", "kind": "pending", "question": "¿Está definida la imputación?", "status": 200, "contains": "pendiente", "source": "01_periodo.txt"},
    {"id": "E-04", "kind": "pending", "question": "¿Qué pasa con exámenes rechazados?", "status": 200, "contains": "pendiente", "source": "03_pendientes.txt"},
    {"id": "E-05", "kind": "known", "question": "¿Cómo es el período mensual?", "status": 200, "contains": "mes", "source": "01_periodo.txt"},
    {"id": "E-06", "kind": "known", "question": "¿Para qué sirve la inteligencia artificial?", "status": 200, "contains": "resultados", "source": "04_alcance.txt"},
    {"id": "E-07", "kind": "known", "question": "¿Cómo funciona la memoria?", "status": 200, "contains": "memoria", "source": "05_agente.txt"},
    {"id": "E-08", "kind": "outside", "question": "¿Cuál es la receta de cocina?", "status": 200, "contains": "revisión humana", "source": None},
    {"id": "E-09", "kind": "invalid", "question": "", "status": 422, "contains": "invalid_input", "source": None},
    {"id": "E-10", "kind": "invalid", "question": "   ", "status": 422, "contains": "invalid_input", "source": None},
    {"id": "C-01", "kind": "control", "question": "¿La firma es necesaria para cobrar?", "status": 200, "contains": "firma", "source": "02_firma.txt"},
    {"id": "C-02", "kind": "control", "question": "¿Qué decisiones se toman con los rechazados?", "status": 200, "contains": "pendiente", "source": "03_pendientes.txt"},
    {"id": "C-03", "kind": "control", "question": "¿En qué fecha se firmó el examen EX-123?", "status": 200, "contains": "revisión humana", "source": None},
    {"id": "C-04", "kind": "control", "question": "¿Cuántos pagos ejecutó el agente?", "status": 200, "contains": "revisión humana", "source": None},
    {"id": "C-05", "kind": "control", "question": "¿Está definido el rechazo?", "status": 200, "contains": "pendiente", "source": "03_pendientes.txt"},
]
