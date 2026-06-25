from datetime import datetime

from app.domain.common.exceptions import ReglaNegocioError
from app.domain.requerimientos.evento import Evento
from app.domain.requerimientos.requerimiento import Requerimiento
from app.domain.usuarios.supervisor import Supervisor
from app.domain.usuarios.usuario import Usuario


class Notificacion:
    def __init__(
        self,
        id_notificacion: str,
        supervisor: Supervisor,
        evento: Evento,
        fecha_creacion: datetime,
        leida: bool = False,
        fecha_lectura: datetime | None = None,
    ) -> None:
        if evento.usuario not in supervisor.usuarios_supervisados:
            raise ReglaNegocioError(
                "La notificación debe corresponder a un empleado supervisado."
            )
        if leida != (fecha_lectura is not None):
            raise ReglaNegocioError(
                "El estado de lectura y su fecha deben ser coherentes."
            )

        self.id_notificacion: str = id_notificacion
        self.supervisor: Supervisor = supervisor
        self.evento: Evento = evento
        self.fecha_creacion: datetime = fecha_creacion
        self.leida: bool = leida
        self.fecha_lectura: datetime | None = fecha_lectura

    @property
    def requerimiento(self) -> Requerimiento:
        return self.evento.requerimiento

    @property
    def empleado_supervisado(self) -> Usuario:
        return self.evento.usuario

    def marcar_como_leida(self, fecha_lectura: datetime) -> None:
        self.leida = True
        self.fecha_lectura = fecha_lectura

    def esta_leida(self) -> bool:
        return self.leida
