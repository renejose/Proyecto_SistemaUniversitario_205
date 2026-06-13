"""
Paquete de modelos del Sistema de Gestión Universitaria.

Contiene todas las entidades del sistema organizadas en módulos individuales.
Importa y exporta todas las clases para uso simplificado.

Uso:
    from modelos import Estudiante, Curso, Matricula, Pago
"""

from modelos.persona import Persona
from modelos.estudiante import Estudiante
from modelos.profesor import Profesor
from modelos.departamento import Departamento
from modelos.materia import Materia
from modelos.curso import Curso
from modelos.inscripcion import Inscripcion
from modelos.calificacion import Calificacion
from modelos.aula import Aula
from modelos.horario import Horario
from modelos.periodo_academico import PeriodoAcademico
from modelos.matricula import Matricula
from modelos.concepto_pago import ConceptoPago
from modelos.pago import Pago

__all__ = [
    "Persona",
    "Estudiante",
    "Profesor",
    "Departamento",
    "Materia",
    "Curso",
    "Inscripcion",
    "Calificacion",
    "Aula",
    "Horario",
    "PeriodoAcademico",
    "Matricula",
    "ConceptoPago",
    "Pago",
]
