from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from app.domain.common.enums import Rol
from app.domain.usuarios.usuario import Usuario


class Supervisor(Usuario):
    @property
    def rol (self) -> Rol :
        return Rol.SUPERVISOR
        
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
        self._usuarios_supervisados: list[Usuario] = []

    @property
    def usuarios_supervisados(self) -> Sequence[Usuario]:
        """
        Devuelve los usuarios supervisados por el supervisor.

        Retorna una secuencia de objetos Usuario que representa a los usuarios
        que se encuentran bajo la supervisión del supervisor actual.

        La colección interna se almacena como una lista privada
        (_usuarios_supervisados), pero este método devuelve una tupla para
        evitar que el código externo pueda modificarla directamente. De esta
        forma, cualquier alta de un usuario supervisado debe realizarse mediante
        el método agregar_usuario_supervisado(), manteniendo el encapsulamiento
        de la clase.

        Returns:
            Sequence[Usuario]: Secuencia de usuarios supervisados. Se expone
            como Sequence porque el consumidor solo necesita recorrer o leer
            los usuarios, no modificarlos.
        """

        return tuple(self._usuarios_supervisados)
    

    def agregar_usuario_supervisado(self, usuario: Usuario) -> None:
        self._usuarios_supervisados.append(usuario)
