"""API local de consulta con validación y documentación OpenAPI."""

from typing import Annotated
from fastapi import FastAPI, HTTPException, Path
from servicio import logic
from servicio.errors import register_errors
from servicio.schemas import ErrorOutput, HealthOutput, PeriodOutput, QueryInput, QueryOutput, RuleOutput

app = FastAPI(title="Examia: servicio de práctica", version="0.1.0",
              description="Consultas con datos ficticios y supervisión humana.")
register_errors(app)
ERRORS = {422: {"model": ErrorOutput}, 500: {"model": ErrorOutput}}


@app.get("/health", response_model=HealthOutput, tags=["sistema"])
def health():
    return {"status": "ok"}


@app.get("/rules/{topic}", response_model=RuleOutput, tags=["reglas"],
         responses={**ERRORS, 404: {"model": ErrorOutput}})
def rule(topic: Annotated[str, Path(min_length=1, max_length=40, pattern=r"^[a-z_]+$")]):
    value = logic.get_rule(topic)
    if value is None:
        raise HTTPException(status_code=404)
    return {"topic": topic, "rule": value}


@app.get("/periods/{year}/{month}", response_model=PeriodOutput, tags=["períodos"], responses=ERRORS)
def period(year: Annotated[int, Path(ge=1, le=9999)], month: Annotated[int, Path(ge=1, le=12)]):
    return {"year": year, "month": month, "period": logic.get_period(year, month)}


@app.post("/queries", response_model=QueryOutput, tags=["consultas"],
          responses={**ERRORS, 503: {"model": ErrorOutput}})
def query(payload: QueryInput):
    return logic.answer_practice_query(payload.question)
