from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from app.domain.common.enums import Rol
from app.domain.common.exceptions import ReglaNegocioError
from app.domain.servicios.servicio import Servicio
from app.domain.usuarios.usuario import Usuario


class Solicitante(Usuario):
    @property
    def rol(self) -> Rol:
        return Rol.SOLICITANTE

    def __init__(
        self,
        id_usuario: str,
        nombre_usuario: str,
        email: str,
        contrasena_hash: str,
        fecha_creacion: datetime,
        servicios: Sequence[Servicio],
        ultimo_acceso: datetime | None = None,
    ) -> None:
        if not servicios:
            raise ReglaNegocioError(
                "El solicitante debe estar suscrito al menos a un servicio."
            )

        super().__init__(
            id_usuario=id_usuario,
            nombre_usuario=nombre_usuario,
            email=email,
            contrasena_hash=contrasena_hash,
            fecha_creacion=fecha_creacion,
            ultimo_acceso=ultimo_acceso,
        )
        self._servicios: tuple[Servicio, ...] = tuple(servicios)

    @property
    def servicios(self) -> Sequence[Servicio]:
        return self._servicios
