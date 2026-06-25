from datetime import datetime

from app.domain.common.enums import CategoriaSolicitud, TipoRequerimiento
from app.domain.requerimientos.requerimiento import Requerimiento
from app.domain.usuarios.solicitante import Solicitante


class Solicitud(Requerimiento):
    def __init__(
        self,
        id_requerimiento: str,
        titulo: str,
        descripcion: str,
        solicitante: Solicitante,
        fecha_creacion: datetime,
        categoria: CategoriaSolicitud,
    ) -> None:
        super().__init__(
            id_requerimiento=id_requerimiento,
            titulo=titulo,
            descripcion=descripcion,
            solicitante=solicitante,
            fecha_creacion=fecha_creacion,
        )
        self.categoria: CategoriaSolicitud = categoria

    def obtener_tipo(self) -> TipoRequerimiento:
        return TipoRequerimiento.SOLICITUD
