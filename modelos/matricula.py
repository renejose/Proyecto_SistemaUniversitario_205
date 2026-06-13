"""
Módulo que define la clase Matricula.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from modelos.estudiante import Estudiante
    from modelos.inscripcion import Inscripcion
    from modelos.pago import Pago
    from modelos.periodo_academico import PeriodoAcademico


class Matricula:
    """
    Representa la matrícula de un estudiante en un periodo académico.
    Es el registro formal que agrupa todas las inscripciones a cursos
    de ese periodo y gestiona los pagos asociados.
    """

    ESTADOS_VALIDOS = ("pendiente", "activa", "cancelada", "finalizada")

    def __init__(
        self,
        codigo: str,
        estudiante: "Estudiante",
        periodo: "PeriodoAcademico",
        fecha_matricula: date | None = None,
        estado: str = "pendiente"
    ) -> None:
        self._codigo = codigo
        self._estudiante = estudiante
        self._periodo = periodo
        self._fecha_matricula = fecha_matricula or date.today()
        self.estado = estado  # Usa setter con validación
        self._costo_total: float = 0.0
        self._inscripciones: list[Inscripcion] = []
        self._pagos: list[Pago] = []

        # Registrar la matrícula en el estudiante
        estudiante.agregar_matricula(self)

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único de la matrícula (ej: 'MAT-2026-001')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código de matrícula no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def estudiante(self) -> "Estudiante":
        """Estudiante matriculado."""
        return self._estudiante

    @property
    def periodo(self) -> "PeriodoAcademico":
        """Periodo académico de la matrícula."""
        return self._periodo

    @property
    def fecha_matricula(self) -> date:
        """Fecha en que se realizó la matrícula."""
        return self._fecha_matricula

    @property
    def estado(self) -> str:
        """Estado de la matrícula (pendiente, activa, cancelada, finalizada)."""
        return self._estado

    @estado.setter
    def estado(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor not in self.ESTADOS_VALIDOS:
            raise ValueError(
                f"Estado '{valor}' no válido. "
                f"Estados permitidos: {', '.join(self.ESTADOS_VALIDOS)}"
            )
        self._estado = valor

    @property
    def costo_total(self) -> float:
        """Costo total de la matrícula."""
        return self._costo_total

    @property
    def inscripciones(self) -> list["Inscripcion"]:
        """Lista de inscripciones a cursos en este periodo."""
        return self._inscripciones.copy()

    @property
    def pagos(self) -> list["Pago"]:
        """Lista de pagos asociados a esta matrícula."""
        return self._pagos.copy()

    # --- Métodos ---

    def agregar_inscripcion(self, inscripcion: "Inscripcion") -> None:
        """Agrega una inscripción de curso a la matrícula."""
        self._inscripciones.append(inscripcion)

    def agregar_pago(self, pago: "Pago") -> None:
        """Registra un pago asociado a esta matrícula."""
        self._pagos.append(pago)

    def calcular_costo_total(self, costo_por_credito: float) -> float:
        """
        Calcula el costo total de la matrícula basado en la suma
        de créditos de todos los cursos inscritos multiplicado
        por el costo por crédito.

        Args:
            costo_por_credito: Costo monetario de cada crédito académico.

        Returns:
            El costo total calculado.
        """
        if costo_por_credito < 0:
            raise ValueError("El costo por crédito no puede ser negativo.")

        total_creditos = self.obtener_total_creditos()
        self._costo_total = total_creditos * costo_por_credito
        return self._costo_total

    def obtener_total_creditos(self) -> int:
        """Calcula el total de créditos inscritos en este periodo."""
        return sum(
            insc.curso.materia.creditos
            for insc in self._inscripciones
            if insc.estado != "retirada"
        )

    def obtener_total_pagado(self) -> float:
        """Calcula el total pagado (solo pagos aprobados)."""
        return sum(
            pago.monto
            for pago in self._pagos
            if pago.estado == "aprobado"
        )

    def obtener_saldo_pendiente(self) -> float:
        """Calcula el saldo pendiente de pago."""
        return max(0, self._costo_total - self.obtener_total_pagado())

    def esta_pagada(self) -> bool:
        """Verifica si la matrícula está completamente pagada."""
        return self.obtener_total_pagado() >= self._costo_total

    def activar(self) -> None:
        """Activa la matrícula (cambia de pendiente a activa)."""
        if self._estado != "pendiente":
            raise ValueError("Solo se pueden activar matrículas en estado pendiente.")
        self._estado = "activa"

    def cancelar(self) -> None:
        """Cancela la matrícula."""
        if self._estado in ("finalizada", "cancelada"):
            raise ValueError(f"No se puede cancelar una matrícula {self._estado}.")
        self._estado = "cancelada"

    def finalizar(self) -> None:
        """Finaliza la matrícula al terminar el periodo."""
        if self._estado != "activa":
            raise ValueError("Solo se pueden finalizar matrículas activas.")
        self._estado = "finalizada"

    def __str__(self) -> str:
        return (
            f"Matrícula [{self._codigo}] | "
            f"Estudiante: {self._estudiante.nombre_completo} | "
            f"Periodo: {self._periodo.nombre} | "
            f"Estado: {self._estado.capitalize()} | "
            f"Créditos: {self.obtener_total_creditos()} | "
            f"Costo: ${self._costo_total:,.2f} | "
            f"Pagado: ${self.obtener_total_pagado():,.2f} | "
            f"Saldo: ${self.obtener_saldo_pendiente():,.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"Matricula(codigo='{self._codigo}', "
            f"estudiante='{self._estudiante.matricula}', "
            f"periodo='{self._periodo.codigo}')"
        )
