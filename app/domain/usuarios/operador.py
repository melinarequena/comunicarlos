from __future__ import annotations

from datetime import datetime

from app.domain.common.enums import Rol
from app.domain.usuarios.usuario import Usuario


class Operador(Usuario):
    @property
    def rol(self) -> Rol:
        return Rol.OPERADOR

    def __init__(
        self,
        id_usuario: str,
        nombre_usuario: str,
        email: str,
        contrasena_hash: str,
        fecha_creacion: datetime,
        ultimo_acceso: datetime | None = None,
    ) -> None:
        self.validar_email_corporativo(email)
        super().__init__(
            id_usuario=id_usuario,
            nombre_usuario=nombre_usuario,
            email=email,
            contrasena_hash=contrasena_hash,
            fecha_creacion=fecha_creacion,
            ultimo_acceso=ultimo_acceso,
        )
