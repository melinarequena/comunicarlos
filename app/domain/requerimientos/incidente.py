from datetime import datetime

from app.domain.common.enums import (
    CategoriaIncidente,
    NivelUrgenciaIncidente,
    TipoRequerimiento,
)
from app.domain.requerimientos.requerimiento import Requerimiento
from app.domain.usuarios.solicitante import Solicitante


class Incidente(Requerimiento):
    def __init__(
        self,
        id_requerimiento: str,
        titulo: str,
        descripcion: str,
        solicitante: Solicitante,
        fecha_creacion: datetime,
        urgencia: NivelUrgenciaIncidente,
        categoria: CategoriaIncidente,
    ) -> None:
        super().__init__(
            id_requerimiento=id_requerimiento,
            titulo=titulo,
            descripcion=descripcion,
            solicitante=solicitante,
            fecha_creacion=fecha_creacion,
        )
        self.urgencia: NivelUrgenciaIncidente = urgencia
        self.categoria: CategoriaIncidente = categoria

    def obtener_tipo(self) -> TipoRequerimiento:
        return TipoRequerimiento.INCIDENTE
