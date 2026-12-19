"""Matriz de práctica para validar los contratos de Examia del bloque 42."""

import hashlib
import json


SCENARIOS = [
    {"id": "MP-01", "kind": "valid", "method": "GET", "path": "/rules/signature", "status": 200,
     "contains": "firma", "requirements": ["RF-01", "RF-04"]},
    {"id": "MP-02", "kind": "valid", "method": "GET", "path": "/periods/2024/2", "status": 200,
     "contains": "2024-02-29", "requirements": ["RF-02", "RF-04"]},
    {"id": "MP-03", "kind": "valid", "method": "POST", "path": "/queries", "json": {"question": "¿Qué exige la firma?"},
     "status": 200, "contains": "02_firma.txt", "requirements": ["RF-03", "RF-04"]},
    {"id": "MP-04", "kind": "invalid", "method": "GET", "path": "/rules/unknown", "status": 404,
     "contains": "http_404", "requirements": ["RF-01", "RF-04"]},
    {"id": "MP-05", "kind": "invalid", "method": "POST", "path": "/queries", "json": {"question": "   "},
     "status": 422, "contains": "invalid_input", "requirements": ["RF-03", "RNF-01"]},
    {"id": "MP-06", "kind": "boundary", "method": "POST", "path": "/queries", "json": {"question": "x" * 501},
     "status": 422, "contains": "invalid_input", "requirements": ["RF-03", "RNF-01"]},
    {"id": "MP-07", "kind": "boundary", "method": "POST", "path": "/queries", "json": {"question": "x" * 500},
     "status": 200, "contains": "revisión humana", "requirements": ["RF-03", "RNF-01"]},
    {"id": "MP-08", "kind": "boundary", "method": "GET", "path": "/periods/2023/2", "status": 200,
     "contains": "2023-02-28", "requirements": ["RF-02", "RF-04"]},
]


def fingerprint(scenarios=SCENARIOS):
    data = json.dumps(scenarios, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def evaluate(case, response):
    return response.status_code == case["status"] and case["contains"].casefold() in response.text.casefold()


def execute(client, scenarios=SCENARIOS):
    results = []
    for case in scenarios:
        kwargs = {"json": case["json"]} if "json" in case else {}
        response = client.request(case["method"], case["path"], **kwargs)
        results.append({"id": case["id"], "passed": evaluate(case, response), "actual_status": response.status_code})
    return results
