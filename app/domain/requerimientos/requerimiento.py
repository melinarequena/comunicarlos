from abc import ABC, abstractmethod
from collections.abc import Sequence
from datetime import datetime

from app.domain.common.enums import EstadoRequerimiento, Rol, TipoRequerimiento
from app.domain.common.exceptions import PermisoDenegado, ReglaNegocioError
from app.domain.requerimientos.comentario import Comentario
from app.domain.requerimientos.evento import Evento
from app.domain.usuarios.operador import Operador
from app.domain.usuarios.solicitante import Solicitante
from app.domain.usuarios.tecnico import Tecnico


class Requerimiento(ABC):
    def __init__(
        self,
        id_requerimiento: str,
        titulo: str,
        descripcion: str,
        solicitante: Solicitante,
        fecha_creacion: datetime,
    ) -> None:
        self.id_requerimiento: str = id_requerimiento
        self.titulo: str = titulo
        self.descripcion: str = descripcion
        self.solicitante: Solicitante = solicitante
        self.fecha_creacion: datetime = fecha_creacion
        self.tecnico_asignado: Tecnico | None = None
        self.estado: EstadoRequerimiento = EstadoRequerimiento.NUEVO
        self._comentarios: list[Comentario] = []
        self._eventos: list[Evento] = []

    @property
    def comentarios(self) -> Sequence[Comentario]:
        return tuple(self._comentarios)

    @property
    def eventos(self) -> Sequence[Evento]:
        return tuple(self._eventos)

    @abstractmethod
    def obtener_tipo(self) -> TipoRequerimiento:
        raise NotImplementedError

    def agregar_comentario(self, comentario: Comentario) -> None:
        if not comentario.pertenece_a(self):
            raise ReglaNegocioError("El comentario pertenece a otro requerimiento.")

        if comentario.autor_tiene_rol(Rol.SUPERVISOR):
            raise PermisoDenegado("El supervisor no puede comentar requerimientos.")

        if comentario.autor_tiene_rol(Rol.SOLICITANTE) and not comentario.fue_escrito_por(
            self.solicitante
        ):
            raise PermisoDenegado(
                "El solicitante solo puede comentar sus propios requerimientos."
            )

        if comentario.autor_tiene_rol(Rol.TECNICO) and not self._fue_escrito_por_tecnico_asignado(
            comentario
        ):
            raise PermisoDenegado(
                "El técnico solo puede comentar requerimientos asignados."
            )

        self._comentarios.append(comentario)

    def agregar_evento(self, evento: Evento) -> None:
        if not evento.pertenece_a(self):
            raise ReglaNegocioError("El evento pertenece a otro requerimiento.")

        self._eventos.append(evento)

    def asignar_tecnico(self, operador: Operador, tecnico: Tecnico) -> None:
        if not operador.tiene_rol(Rol.OPERADOR):
            raise PermisoDenegado("Solo un operador puede asignar requerimientos.")

        if self.estado != EstadoRequerimiento.NUEVO:
            raise ReglaNegocioError(
                "Solo se puede asignar un requerimiento en estado NUEVO."
            )

        self.tecnico_asignado = tecnico
        self.estado = EstadoRequerimiento.ASIGNADO

    def reasignar_tecnico(self, operador: Operador, tecnico: Tecnico) -> None:
        if not operador.tiene_rol(Rol.OPERADOR):
            raise PermisoDenegado("Solo un operador puede reasignar requerimientos.")

        if self.tecnico_asignado is None:
            raise ReglaNegocioError(
                "No se puede reasignar un requerimiento sin técnico asignado."
            )

        if self.estado == EstadoRequerimiento.RESUELTO:
            raise ReglaNegocioError("No se puede reasignar un requerimiento resuelto.")

        self.tecnico_asignado = tecnico
        self.estado = EstadoRequerimiento.ASIGNADO

    def derivar(self, tecnico_origen: Tecnico, tecnico_destino: Tecnico) -> None:
        if self.tecnico_asignado is None:
            raise ReglaNegocioError(
                "No se puede derivar un requerimiento sin técnico asignado."
            )

        if self.tecnico_asignado is not tecnico_origen:
            raise PermisoDenegado(
                "Solo el técnico asignado puede derivar el requerimiento."
            )

        if self.estado == EstadoRequerimiento.RESUELTO:
            raise ReglaNegocioError("No se puede derivar un requerimiento resuelto.")

        self.tecnico_asignado = tecnico_destino
        self.estado = EstadoRequerimiento.ASIGNADO

    def marcar_como_en_proceso(self) -> None:
        if self.tecnico_asignado is None:
            raise ReglaNegocioError(
                "No se puede marcar en proceso sin un técnico asignado."
            )

        if self.estado == EstadoRequerimiento.RESUELTO:
            raise ReglaNegocioError(
                "No se puede poner en proceso un requerimiento resuelto."
            )

        self.estado = EstadoRequerimiento.EN_PROCESO

    def marcar_como_resuelto(self, tecnico: Tecnico) -> None:
        if self.tecnico_asignado is None:
            raise ReglaNegocioError("No se puede resolver sin un técnico asignado.")

        if self.tecnico_asignado is not tecnico:
            raise PermisoDenegado(
                "Solo el técnico asignado puede resolver el requerimiento."
            )

        self.estado = EstadoRequerimiento.RESUELTO

    def marcar_como_reabierto(self, comentario: Comentario) -> None:
        if self.estado != EstadoRequerimiento.RESUELTO:
            raise ReglaNegocioError(
                "No se puede reabrir un requerimiento que no esté resuelto."
            )

        if not (
            comentario.autor_tiene_rol(Rol.OPERADOR)
            or comentario.autor_tiene_rol(Rol.TECNICO)
        ):
            raise PermisoDenegado(
                "Solo un operador o técnico puede reabrir el requerimiento."
            )

        self.agregar_comentario(comentario)
        self.estado = EstadoRequerimiento.REABIERTO

    def _fue_escrito_por_tecnico_asignado(self, comentario: Comentario) -> bool:
        return self.tecnico_asignado is not None and comentario.fue_escrito_por(
            self.tecnico_asignado
        )