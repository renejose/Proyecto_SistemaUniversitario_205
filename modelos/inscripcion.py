"""
Módulo que define la clase Inscripcion.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from modelos.calificacion import Calificacion
from modelos.enums import EstadoInscripcion
from modelos.excepciones import DatoInvalidoError, TransicionEstadoError

if TYPE_CHECKING:
    from modelos.estudiante import Estudiante
    from modelos.curso import Curso


class Inscripcion:
    """
    Representa la inscripción de un estudiante en un curso específico.
    Gestiona las calificaciones del estudiante en ese curso y calcula
    la nota final ponderada.
    """

    # EstadoInscripcion se usa en lugar de ESTADOS_VALIDOS
    NOTA_MINIMA_APROBACION = 6.0

    def __init__(
        self,
        codigo: str,
        estudiante: "Estudiante",
        curso: "Curso",
        fecha_inscripcion: date | None = None,
        estado: str = "activa"
    ) -> None:
        self._codigo = codigo
        self._estudiante = estudiante
        self._curso = curso
        self._fecha_inscripcion = fecha_inscripcion or date.today()
        self.estado = estado  # Usa setter con validación
        self._calificaciones: list[Calificacion] = []

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único de la inscripción."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El código de inscripción no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def estudiante(self) -> "Estudiante":
        """Estudiante inscrito."""
        return self._estudiante

    @property
    def curso(self) -> "Curso":
        """Curso en el que está inscrito."""
        return self._curso

    @property
    def fecha_inscripcion(self) -> date:
        """Fecha en que se realizó la inscripción."""
        return self._fecha_inscripcion

    @property
    def estado(self) -> str:
        """Estado de la inscripción (activa, retirada, aprobada, reprobada)."""
        return self._estado

    @estado.setter
    def estado(self, valor: str | EstadoInscripcion) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = EstadoInscripcion(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Estado '{valor}' no válido. "
                    f"Estados permitidos: {', '.join(e.value for e in EstadoInscripcion)}"
                )
        self._estado = valor.value

    @property
    def calificaciones(self) -> list[Calificacion]:
        """Lista de calificaciones registradas."""
        return self._calificaciones.copy()

    # --- Métodos ---

    def agregar_calificacion(self, calificacion: Calificacion) -> None:
        """
        Agrega una calificación a la inscripción.
        Verifica que la suma de porcentajes no exceda 100%.
        """
        porcentaje_actual = sum(c.porcentaje for c in self._calificaciones)
        if porcentaje_actual + calificacion.porcentaje > 100:
            raise DatoInvalidoError(
                f"No se puede agregar la calificación. "
                f"Porcentaje actual: {porcentaje_actual}%, "
                f"intentando agregar: {calificacion.porcentaje}%. "
                f"El total excedería el 100%."
            )
        self._calificaciones.append(calificacion)

    def calcular_nota_final(self) -> float | None:
        """
        Calcula la nota final ponderada de todas las calificaciones.
        Retorna None si no hay calificaciones registradas.
        """
        if not self._calificaciones:
            return None

        nota_final = sum(c.nota_ponderada() for c in self._calificaciones)
        return round(nota_final, 2)

    def esta_aprobada(self) -> bool:
        """Verifica si la inscripción está aprobada según la nota mínima."""
        nota = self.calcular_nota_final()
        if nota is None:
            return False
        return nota >= self.NOTA_MINIMA_APROBACION

    def finalizar(self) -> None:
        """
        Finaliza la inscripción estableciendo el estado según la nota obtenida.
        """
        if self.esta_aprobada():
            self._estado = EstadoInscripcion.APROBADA.value
        else:
            self._estado = EstadoInscripcion.REPROBADA.value

    def retirar(self) -> None:
        """Retira al estudiante del curso."""
        if self._estado != EstadoInscripcion.ACTIVA.value:
            raise TransicionEstadoError("Solo se pueden retirar inscripciones activas.")
        self._estado = EstadoInscripcion.RETIRADA.value

    def obtener_porcentaje_evaluado(self) -> float:
        """Retorna el porcentaje total evaluado hasta el momento."""
        return sum(c.porcentaje for c in self._calificaciones)

    def __str__(self) -> str:
        nota = self.calcular_nota_final()
        nota_str = f"{nota:.2f}" if nota is not None else "Sin calificar"
        return (
            f"Inscripción [{self._codigo}] | "
            f"Estudiante: {self._estudiante.nombre_completo} | "
            f"Curso: {self._curso.codigo_curso} | "
            f"Estado: {self._estado.capitalize()} | "
            f"Nota Final: {nota_str}"
        )

    def __repr__(self) -> str:
        return (
            f"Inscripcion(codigo='{self._codigo}', "
            f"estudiante='{self._estudiante.matricula}', "
            f"curso='{self._curso.codigo_curso}')"
        )
