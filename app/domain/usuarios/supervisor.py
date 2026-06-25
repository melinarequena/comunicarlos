from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from app.domain.common.enums import Rol
from app.domain.common.exceptions import ReglaNegocioError
from app.domain.usuarios.operador import Operador
from app.domain.usuarios.tecnico import Tecnico
from app.domain.usuarios.usuario import Usuario

UsuarioSupervisado = Operador | Tecnico


class Supervisor(Usuario):
    def __init__(
        self,
        id_usuario: str,
        nombre_usuario: str,
        email: str,
        contrasena_hash: str,
        fecha_creacion: datetime,
        ultimo_acceso: datetime | None = None,
    ) -> None:
        super().__init__(
            id_usuario=id_usuario,
            nombre_usuario=nombre_usuario,
            email=email,
            contrasena_hash=contrasena_hash,
            fecha_creacion=fecha_creacion,
            ultimo_acceso=ultimo_acceso,
        )
        self._usuarios_supervisados: list[UsuarioSupervisado] = []

    @property
    def rol(self) -> Rol:
        return Rol.SUPERVISOR

    @property
    def usuarios_supervisados(self) -> Sequence[UsuarioSupervisado]:
        return tuple(self._usuarios_supervisados)

    def agregar_usuario_supervisado(self, usuario: Usuario) -> None:
        if not isinstance(usuario, (Operador, Tecnico)):
            raise ReglaNegocioError(
                "Un supervisor solo puede monitorear operadores y técnicos."
            )
        if usuario in self._usuarios_supervisados:
            raise ReglaNegocioError("El usuario ya se encuentra supervisado.")

        self._usuarios_supervisados.append(usuario)
