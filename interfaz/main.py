"""Interfaz local de práctica; transmite consultas a la API de Examia."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_URL = os.getenv("API_URL", "http://api:8000").rstrip("/")
PAGE = b'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Examia - practica</title>
<h1>Examia: consulta de practica</h1><p>Solo datos ficticios. La respuesta indica el modo utilizado.</p>
<form id="form"><label>Pregunta <input id="question" maxlength="500" required></label><button>Consultar</button></form>
<pre id="result"></pre><script>
document.getElementById('form').onsubmit=async(e)=>{e.preventDefault();
const r=await fetch('/queries',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:document.getElementById('question').value})});
document.getElementById('result').textContent=JSON.stringify(await r.json(),null,2);};</script></html>'''


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # No registrar rutas ni datos enviados a la interfaz.
        pass

    def reply(self, status, content, content_type="application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/health":
            self.reply(200, b'{"status":"ok"}')
        elif self.path == "/":
            self.reply(200, PAGE, "text/html; charset=utf-8")
        else:
            self.reply(404, b'{"code":"not_found"}')

    def do_POST(self):
        if self.path != "/queries":
            self.reply(404, b'{"code":"not_found"}')
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if not 0 < length <= 4096:
            self.reply(413, b'{"code":"invalid_size"}')
            return
        body = self.rfile.read(length)
        request = Request(f"{API_URL}/queries", data=body, method="POST", headers={"Content-Type": "application/json"})
        try:
            with urlopen(request, timeout=30) as response:
                self.reply(response.status, response.read())
        except HTTPError as error:
            self.reply(error.code, error.read())
        except (URLError, TimeoutError, OSError):
            self.reply(502, json.dumps({"code": "api_unavailable", "message": "API no disponible."}).encode())


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
