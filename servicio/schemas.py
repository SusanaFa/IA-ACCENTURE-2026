"""Contratos de entrada y salida del servicio de práctica."""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class QueryInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=3, max_length=500, strict=True,
                          description="Pregunta ficticia sobre las reglas de Examia.",
                          examples=["¿Qué exige la firma?"])

    @field_validator("question", mode="before")
    @classmethod
    def strip_question(cls, value):
        return value.strip() if isinstance(value, str) else value


class QueryOutput(BaseModel):
    answer: str = Field(description="Respuesta o solicitud de revisión humana.")
    sources: list[str] = Field(description="Fuentes recuperadas en el corpus ficticio.")
    trace_id: str = Field(description="Identificador de la consulta.")
    mode: str = Field(description="Modo explícito: real o simulado.")


class RuleOutput(BaseModel):
    topic: str = Field(description="Clave de la regla solicitada.")
    rule: str = Field(description="Regla confirmada o pendiente de revisión.")


class PeriodOutput(BaseModel):
    year: int = Field(description="Año solicitado.")
    month: int = Field(description="Mes solicitado.")
    period: str = Field(description="Primer y último día del mes.")


class HealthOutput(BaseModel):
    status: str = Field(description="Estado del proceso, no de servicios externos.")


class ErrorOutput(BaseModel):
    code: str = Field(description="Código estable del error.")
    message: str = Field(description="Descripción general sin valores recibidos.")
