from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import TYPE_CHECKING

from app.domain.common.enums import TipoEvento
from app.domain.usuarios.usuario import Usuario

if TYPE_CHECKING:
    from app.domain.requerimientos.requerimiento import Requerimiento


@dataclass(frozen=True, slots=True)
class Evento:
    id_evento: str
    tipo_evento: TipoEvento
    usuario: Usuario
    requerimiento: Requerimiento
    fecha_evento: datetime
    detalles: str

    def pertenece_a(self, requerimiento: Requerimiento) -> bool:
        return self.requerimiento is requerimiento
