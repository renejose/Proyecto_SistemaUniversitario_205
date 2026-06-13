"""
Módulo que define la clase Curso.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from modelos.materia import Materia
from modelos.profesor import Profesor
from modelos.aula import Aula
from modelos.horario import Horario
from modelos.periodo_academico import PeriodoAcademico

if TYPE_CHECKING:
    from modelos.inscripcion import Inscripcion


class Curso:
    """
    Representa una sección o grupo de una materia ofrecida en un periodo académico.
    Un curso tiene un profesor asignado, un aula, un horario y un cupo máximo.
    """

    def __init__(
        self,
        codigo_curso: str,
        materia: Materia,
        profesor: Profesor,
        aula: Aula,
        horario: Horario,
        periodo: PeriodoAcademico,
        cupo_maximo: int = 30
    ) -> None:
        self._codigo_curso = codigo_curso
        self._materia = materia
        self._profesor = profesor
        self._aula = aula
        self._horario = horario
        self._periodo = periodo
        self.cupo_maximo = cupo_maximo  # Usa setter con validación
        self._inscripciones: list[Inscripcion] = []

        # Registrar el curso en el profesor
        profesor.asignar_curso(self)

    # --- Propiedades ---

    @property
    def codigo_curso(self) -> str:
        """Código único del curso (ej: 'MAT101-A')."""
        return self._codigo_curso

    @codigo_curso.setter
    def codigo_curso(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        self._codigo_curso = valor.strip()

    @property
    def materia(self) -> Materia:
        """Materia a la que pertenece este curso."""
        return self._materia

    @property
    def profesor(self) -> Profesor:
        """Profesor asignado al curso."""
        return self._profesor

    @property
    def aula(self) -> Aula:
        """Aula donde se imparte el curso."""
        return self._aula

    @aula.setter
    def aula(self, valor: Aula) -> None:
        self._aula = valor

    @property
    def horario(self) -> Horario:
        """Horario del curso."""
        return self._horario

    @horario.setter
    def horario(self, valor: Horario) -> None:
        self._horario = valor

    @property
    def periodo(self) -> PeriodoAcademico:
        """Periodo académico al que pertenece el curso."""
        return self._periodo

    @property
    def cupo_maximo(self) -> int:
        """Cupo máximo de estudiantes."""
        return self._cupo_maximo

    @cupo_maximo.setter
    def cupo_maximo(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"El cupo máximo debe ser mayor a 0. Valor recibido: {valor}")
        self._cupo_maximo = valor

    @property
    def inscripciones(self) -> list["Inscripcion"]:
        """Lista de inscripciones activas en el curso."""
        return self._inscripciones.copy()

    # --- Métodos ---

    def obtener_cantidad_inscritos(self) -> int:
        """Retorna la cantidad de estudiantes inscritos activamente."""
        return sum(1 for i in self._inscripciones if i.estado == "activa")

    def hay_cupo(self) -> bool:
        """Verifica si hay cupo disponible en el curso."""
        return self.obtener_cantidad_inscritos() < self._cupo_maximo

    def agregar_inscripcion(self, inscripcion: "Inscripcion") -> None:
        """
        Agrega una inscripción al curso.
        Verifica que haya cupo disponible.
        """
        if not self.hay_cupo():
            raise ValueError(
                f"No hay cupo disponible en el curso '{self._codigo_curso}'. "
                f"Cupo máximo: {self._cupo_maximo}"
            )
        self._inscripciones.append(inscripcion)

    def obtener_cupos_disponibles(self) -> int:
        """Retorna la cantidad de cupos disponibles."""
        return self._cupo_maximo - self.obtener_cantidad_inscritos()

    def __str__(self) -> str:
        return (
            f"Curso [{self._codigo_curso}] {self._materia.nombre} | "
            f"Prof. {self._profesor.nombre_completo} | "
            f"Aula: {self._aula.codigo} | "
            f"{self._horario} | "
            f"Inscritos: {self.obtener_cantidad_inscritos()}/{self._cupo_maximo}"
        )

    def __repr__(self) -> str:
        return (
            f"Curso(codigo_curso='{self._codigo_curso}', "
            f"materia='{self._materia.codigo}', "
            f"profesor='{self._profesor.codigo_empleado}')"
        )
