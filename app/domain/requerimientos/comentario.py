from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from app.domain.usuarios.usuario import Usuario
from app.domain.common.enums import Rol

if TYPE_CHECKING:
    from app.domain.requerimientos.requerimiento import Requerimiento


@dataclass(frozen=True, slots=True)
class Comentario:
    id_comentario: str
    texto: str
    autor: Usuario
    fecha_creacion: datetime
    requerimiento: Requerimiento

    def pertenece_a(self, requerimiento: Requerimiento) -> bool:
        return self.requerimiento is requerimiento

    def fue_escrito_por(self, usuario: Usuario) -> bool:
        return self.autor is usuario

    def autor_tiene_rol(self, rol: Rol) -> bool:
        return self.autor.tiene_rol(rol)