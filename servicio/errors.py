"""Respuestas HTTP comunes sin reflejar datos de la petición o excepción."""

from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from servicio.logic import ServiceUnavailable


def register_errors(app):
    @app.exception_handler(RequestValidationError)
    async def invalid_input(request, exc):
        return JSONResponse(status_code=422, content={"code": "invalid_input", "message": "Entrada inválida."})

    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        return JSONResponse(status_code=exc.status_code,
                            content={"code": f"http_{exc.status_code}", "message": "Solicitud no disponible."},
                            headers=exc.headers)

    @app.exception_handler(ServiceUnavailable)
    async def unavailable(request, exc):
        return JSONResponse(status_code=503, content={"code": "unavailable", "message": "Servicio no configurado."})

    @app.exception_handler(Exception)
    async def unexpected(request, exc):
        return JSONResponse(status_code=500, content={"code": "internal_error", "message": "Error interno."})
