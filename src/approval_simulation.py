"""Ejercicio aislado de revisión humana, sin acciones externas."""

from dataclasses import dataclass, field
from enum import Enum


class Status(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    COMPLETED = "completed"


@dataclass
class ReviewSimulation:
    """Simula una solicitud ficticia y conserva eventos solo en memoria."""

    request_id: str
    _status: Status = field(default=Status.PENDING, init=False, repr=False)
    _events: list[str] = field(default_factory=lambda: ["created"], init=False, repr=False)

    def __post_init__(self):
        if not self.request_id.strip():
            raise ValueError("El identificador no puede estar vacío")

    @property
    def status(self) -> Status:
        return self._status

    @property
    def events(self) -> tuple[str, ...]:
        return tuple(self._events)

    def decide(self, approved: bool) -> None:
        # La decisión se recibe explícitamente, nunca desde el modelo.
        if type(approved) is not bool:
            raise ValueError("La decisión debe ser True o False")
        if self._status != Status.PENDING:
            raise ValueError("La solicitud ya fue revisada")
        self._status = Status.APPROVED if approved else Status.REJECTED
        self._events.append(self._status.value)

    def execute(self) -> str:
        # Solo devuelve un texto de demostración; no realiza ninguna operación.
        if self._status != Status.APPROVED:
            raise ValueError("Se requiere aprobación antes de ejecutar la simulación")
        self._status = Status.COMPLETED
        self._events.append(self._status.value)
        return "Acción ficticia simulada; no se realizaron cambios reales."
