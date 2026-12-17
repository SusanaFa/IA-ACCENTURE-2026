"""Puntuación orientativa de riesgos del curso, con estimaciones revisables."""


def risk_score(probability: int, impact: int) -> int:
    if type(probability) is not int or type(impact) is not int or not (1 <= probability <= 5 and 1 <= impact <= 5):
        raise ValueError("Probabilidad e impacto deben ser enteros de 1 a 5")
    return probability * impact


def risk_category(score: int) -> str:
    if type(score) is not int or not 1 <= score <= 25:
        raise ValueError("El puntaje debe ser un entero de 1 a 25")
    if score >= 15:
        return "critical"
    if score >= 9:
        return "high"
    if score >= 4:
        return "medium"
    return "low"


def is_boundary(probability: int, impact: int) -> bool:
    category = risk_category(risk_score(probability, impact))
    neighbors = ((probability + 1, impact), (probability - 1, impact),
                 (probability, impact + 1), (probability, impact - 1))
    return any(risk_category(risk_score(p, i)) != category
               for p, i in neighbors if 1 <= p <= 5 and 1 <= i <= 5)


RISKS = [
    {"risk": "Interpretación incorrecta de firma y liberación", "probability": 3, "impact": 5,
     "mitigation": "Fuente corregida y salvaguarda acotada (bloques 24–26)", "review": "Revisión humana antes de usar la respuesta para decidir cobros o pagos"},
    {"risk": "Regla pendiente presentada como confirmada", "probability": 3, "impact": 5,
     "mitigation": "Reglas pendientes visibles en herramientas y corpus (bloques 21 y 24)", "review": "La persona responsable define la regla antes de calcular"},
    {"risk": "Inyección en documento recuperado", "probability": 3, "impact": 5,
     "mitigation": "Filtro, delimitación y pausa ante sospecha (bloque 31)", "review": "Revisión humana del documento antes de continuar"},
    {"risk": "Cita que no respalda una afirmación", "probability": 3, "impact": 4,
     "mitigation": "Fuentes recuperadas y trazas por consulta (bloques 26 y 31)", "review": "Revisión humana de afirmación y fuente"},
    {"risk": "Exposición de información en registros", "probability": 1, "impact": 5,
     "mitigation": "Eventos sin contenido y datos ficticios (bloque 31)", "review": "Revisar destino y acceso a registros antes de usar datos reales"},
    {"risk": "Selección de prompt fabricada fuera de la revisión", "probability": 2, "impact": 5,
     "mitigation": "Huella y pausa local de revisión (bloque 32)", "review": "Verificar identidad y aprobación fuera del prototipo antes de despliegue"},
    {"risk": "Costo o latencia desconocidos", "probability": 2, "impact": 3,
     "mitigation": "Medición parcial de tiempo y tokens (bloques 28 y 31)", "review": "Una persona revisa cuota y facturación antes de ampliar uso"},
]


def assess_risks(risks=RISKS) -> list[dict]:
    """Agrega categorías y sensibilidad, sin mutar los datos originales."""
    assessed = []
    for item in risks:
        score = risk_score(item["probability"], item["impact"])
        assessed.append({**item, "score": score, "category": risk_category(score),
                         "boundary": is_boundary(item["probability"], item["impact"])})
    return sorted(assessed, key=lambda item: -item["score"])


def main():
    for item in assess_risks():
        suffix = " [REVISAR LÍMITE]" if item["boundary"] else ""
        print(f"{item['category']}: {item['score']} — {item['risk']}{suffix}")


if __name__ == "__main__":
    main()
