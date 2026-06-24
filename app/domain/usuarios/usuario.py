from __future__ import annotations
from abc import ABC, abstractmethod


from datetime import datetime, timezone

from app.domain.common.enums import Rol


class Usuario(ABC):
    def __init__(
        self,
        id_usuario: str,
        nombre_usuario: str,
        email: str,
        contrasena_hash: str,
        fecha_creacion: datetime,
        ultimo_acceso: datetime | None = None,
    ) -> None:
        self.id_usuario: str = id_usuario
        self.nombre_usuario: str = nombre_usuario
        self.email: str = email
        self.contrasena_hash: str = contrasena_hash
        self.fecha_creacion: datetime = fecha_creacion
        self.ultimo_acceso: datetime | None = ultimo_acceso

    @property
    @abstractmethod
    def rol(self) -> Rol:
        pass

    def registrar_acceso(self) -> None:
        self.ultimo_acceso = datetime.now(timezone.utc)
