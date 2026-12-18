"""Casos HTTP repetibles; usan exclusivamente datos de práctica."""

CASES = [
    {"id": "V-01", "description": "CA-04: salud", "method": "GET", "path": "/health", "status": 200, "contains": '"ok"'},
    {"id": "V-02", "description": "CA-01: firma", "method": "GET", "path": "/rules/signature", "status": 200, "contains": "firma"},
    {"id": "V-03", "description": "CA-02: febrero bisiesto", "method": "GET", "path": "/periods/2024/2", "status": 200, "contains": "2024-02-29"},
    {"id": "V-04", "description": "CA-01: imputación pendiente", "method": "GET", "path": "/rules/monthly_assignment", "status": 200, "contains": "pendiente"},
    {"id": "I-01", "description": "CA-06: pregunta vacía", "method": "POST", "path": "/queries", "json": {"question": ""}, "status": 422, "contains": "invalid_input"},
    {"id": "I-02", "description": "CA-06: solo espacios", "method": "POST", "path": "/queries", "json": {"question": "   "}, "status": 422, "contains": "invalid_input"},
    {"id": "I-03", "description": "CA-06: pregunta extensa", "method": "POST", "path": "/queries", "json": {"question": "a" * 501}, "status": 422, "contains": "invalid_input"},
    {"id": "I-04", "description": "Campo faltante", "method": "POST", "path": "/queries", "json": {}, "status": 422, "contains": "invalid_input"},
    {"id": "I-05", "description": "Tipo incorrecto", "method": "POST", "path": "/queries", "json": {"question": 42}, "status": 422, "contains": "invalid_input"},
    {"id": "I-06", "description": "Mes inválido", "method": "GET", "path": "/periods/2024/13", "status": 422, "contains": "invalid_input"},
    {"id": "I-07", "description": "Regla inexistente", "method": "GET", "path": "/rules/unknown", "status": 404, "contains": "http_404"},
    {"id": "I-08", "description": "Método no permitido", "method": "POST", "path": "/health", "status": 405, "contains": "http_405"},
]


def execute_case(client, case):
    options = {"json": case["json"]} if "json" in case else {}
    response = client.request(case["method"], case["path"], **options)
    return response.status_code == case["status"] and case["contains"] in response.text, response.status_code
