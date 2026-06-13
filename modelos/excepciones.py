"""
Módulo de excepciones personalizadas para el dominio universitario.
"""

class ReglaNegocioError(Exception):
    """Excepción base para violaciones de reglas de negocio."""
    pass

class TransicionEstadoError(ReglaNegocioError):
    """Excepción para cuando se intenta realizar una transición de estado inválida."""
    pass

class CupoExcedidoError(ReglaNegocioError):
    """Excepción para cuando no hay cupo disponible en un curso."""
    pass

class MontoInvalidoError(ReglaNegocioError):
    """Excepción para montos financieros inválidos."""
    pass

class DatoInvalidoError(ValueError):
    """Excepción para datos de entrada inválidos o formatos incorrectos (extiende ValueError)."""
    pass

class SolapamientoHorarioError(ReglaNegocioError):
    """Excepción para conflictos de horarios."""
    pass
