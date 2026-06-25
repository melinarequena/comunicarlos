from dataclasses import dataclass

from app.domain.common.enums import TipoServicio


@dataclass(frozen=True, slots=True)
class Servicio:
    id_servicio: str
    tipo_servicio: TipoServicio
