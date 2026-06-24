class ReglaNegocioError(Exception):
    """Error base para las reglas del dominio."""


class PermisoDenegado(ReglaNegocioError):
    """La operación no está permitida para el usuario actual."""


class EntidadNoEncontrada(ReglaNegocioError):
    """No se encontró una entidad requerida por una operación de dominio."""
