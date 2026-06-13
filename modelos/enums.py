"""
Módulo que define enumeraciones para tipificar estados y constantes del dominio.
"""

from enum import Enum

class EstadoPersona(str, Enum):
    ACTIVO = "activo"
    INACTIVO = "inactivo"
    GRADUADO = "graduado"
    SUSPENDIDO = "suspendido"

class TituloAcademico(str, Enum):
    LICENCIATURA = "licenciatura"
    MAESTRIA = "maestria"
    DOCTORADO = "doctorado"
    POSDOCTORADO = "posdoctorado"

class TipoContrato(str, Enum):
    TIEMPO_COMPLETO = "tiempo_completo"
    MEDIO_TIEMPO = "medio_tiempo"
    CATEDRATICO = "catedratico"

class EstadoPeriodo(str, Enum):
    PLANIFICACION = "planificacion"
    ACTIVO = "activo"
    FINALIZADO = "finalizado"

class TipoAula(str, Enum):
    TEORICA = "teorica"
    LABORATORIO = "laboratorio"

class EstadoMatricula(str, Enum):
    PENDIENTE = "pendiente"
    ACTIVA = "activa"
    CANCELADA = "cancelada"
    FINALIZADA = "finalizada"

class EstadoInscripcion(str, Enum):
    ACTIVA = "activa"
    RETIRADA = "retirada"
    APROBADA = "aprobada"
    REPROBADA = "reprobada"

class TipoCalificacion(str, Enum):
    PARCIAL = "parcial"
    FINAL = "final"
    TAREA = "tarea"
    PROYECTO = "proyecto"
    LABORATORIO = "laboratorio"
    QUIZ = "quiz"

class TipoConceptoPago(str, Enum):
    MATRICULA = "matricula"
    LABORATORIO = "laboratorio"
    BIBLIOTECA = "biblioteca"
    OTRO = "otro"

class EstadoPago(str, Enum):
    PENDIENTE = "pendiente"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"
    ANULADO = "anulado"

class MetodoPago(str, Enum):
    EFECTIVO = "efectivo"
    TARJETA = "tarjeta"
    TRANSFERENCIA = "transferencia"
    CHEQUE = "cheque"
