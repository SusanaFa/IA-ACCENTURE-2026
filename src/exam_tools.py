from langchain_core.tools import tool
from calendar import monthrange
from pydantic import BaseModel, Field


@tool
def get_exam_rule(topic: str) -> str:
    """Usar para consultar requisitos de firma, imputación mensual o rechazados.

    El tema debe ser signature, monthly_assignment o rejected_exam.
    """
    # Conserva separadas las reglas confirmadas y las pendientes.
    rules = {
        "signature": (
            "La firma del examen es requisito para el cobro al centro "
            "y el pago al médico; no es necesario esperar su liberación."
        ),
        "monthly_assignment": (
            "La fecha que determina la imputación mensual está pendiente "
            "de confirmación; requiere revisión humana."
        ),
        "rejected_exam": (
            "El tratamiento de exámenes rechazados está pendiente de "
            "definición; requiere revisión humana."
        ),
    }
    return rules.get(
        topic.strip().lower(),
        "Regla desconocida. Temas disponibles: signature, "
        "monthly_assignment y rejected_exam.",
    )


class MonthlyPeriodInput(BaseModel):
    """Parámetros del período mensual solicitado."""

    year: int = Field(ge=1, le=9999, description="Año del período")
    month: int = Field(ge=1, le=12, description="Mes del período")


@tool(args_schema=MonthlyPeriodInput)
def get_monthly_period(year: int, month: int) -> str:
    """Usar cuando se solicitan el primer y último día de un mes concreto."""
    # La fecha de imputación de cada examen sigue pendiente de definición.
    last_day = monthrange(year, month)[1]
    return f"{year:04d}-{month:02d}-01 a {year:04d}-{month:02d}-{last_day:02d}"
