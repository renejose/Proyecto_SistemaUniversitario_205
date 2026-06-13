"""
Módulo que define la clase Estudiante.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from modelos.persona import Persona
from modelos.enums import EstadoPersona
from modelos.excepciones import DatoInvalidoError

if TYPE_CHECKING:
    from modelos.matricula import Matricula


class Estudiante(Persona):
    """
    Representa a un estudiante de la universidad.
    Hereda de Persona y agrega atributos académicos como matrícula,
    carrera, estado y la lista de matrículas por periodo.
    """

    # Se usará EstadoPersona en lugar de tupla de strings

    def __init__(
        self,
        nombre: str,
        apellido: str,
        documento_identidad: str,
        email: str,
        fecha_nacimiento: date,
        matricula: str,
        fecha_ingreso: date,
        carrera: str,
        telefono: str = "",
        direccion: str = "",
        estado: str = "activo"
    ) -> None:
        super().__init__(
            nombre=nombre,
            apellido=apellido,
            documento_identidad=documento_identidad,
            email=email,
            fecha_nacimiento=fecha_nacimiento,
            telefono=telefono,
            direccion=direccion
        )
        self._matricula = matricula
        self._fecha_ingreso = fecha_ingreso
        self._carrera = carrera
        self.estado = estado  # Usa setter con validación
        self._matriculas: list[Matricula] = []

    # --- Propiedades ---

    @property
    def matricula(self) -> str:
        """Código de matrícula del estudiante (ej: 'EST-2026-001')."""
        return self._matricula

    @matricula.setter
    def matricula(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("La matrícula no puede estar vacía.")
        self._matricula = valor.strip()

    @property
    def fecha_ingreso(self) -> date:
        """Fecha de ingreso a la universidad."""
        return self._fecha_ingreso

    @fecha_ingreso.setter
    def fecha_ingreso(self, valor: date) -> None:
        self._fecha_ingreso = valor

    @property
    def carrera(self) -> str:
        """Carrera que cursa el estudiante."""
        return self._carrera

    @carrera.setter
    def carrera(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("La carrera no puede estar vacía.")
        self._carrera = valor.strip()

    @property
    def estado(self) -> str:
        """Estado del estudiante (activo, inactivo, graduado, suspendido)."""
        return self._estado

    @estado.setter
    def estado(self, valor: str | EstadoPersona) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = EstadoPersona(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Estado '{valor}' no válido. "
                    f"Estados permitidos: {', '.join(e.value for e in EstadoPersona)}"
                )
        self._estado = valor.value

    @property
    def matriculas(self) -> list["Matricula"]:
        """Lista de matrículas del estudiante por periodo académico."""
        return self._matriculas.copy()

    # --- Métodos ---

    def agregar_matricula(self, matricula_periodo: "Matricula") -> None:
        """Registra una matrícula de periodo académico para el estudiante."""
        self._matriculas.append(matricula_periodo)

    def obtener_promedio_general(self) -> float:
        """
        Calcula el promedio general del estudiante considerando
        todas las inscripciones de todas las matrículas.
        """
        todas_notas: list[float] = []
        todos_creditos: list[int] = []

        for mat in self._matriculas:
            for inscripcion in mat.inscripciones:
                nota_final = inscripcion.calcular_nota_final()
                if nota_final is not None:
                    todas_notas.append(nota_final)
                    todos_creditos.append(inscripcion.curso.materia.creditos)

        if not todas_notas:
            return 0.0

        # Promedio ponderado por créditos
        suma_ponderada = sum(n * c for n, c in zip(todas_notas, todos_creditos))
        total_creditos = sum(todos_creditos)
        return suma_ponderada / total_creditos if total_creditos > 0 else 0.0

    def esta_solvente(self) -> bool:
        """
        Verifica si el estudiante está al día con sus pagos.
        Retorna True si todas las matrículas activas están pagadas.
        """
        from modelos.enums import EstadoMatricula
        for mat in self._matriculas:
            if mat.estado == EstadoMatricula.ACTIVA.value and not mat.esta_pagada():
                return False
        return True

    def obtener_total_creditos_aprobados(self) -> int:
        """Calcula el total de créditos aprobados por el estudiante."""
        from modelos.enums import EstadoInscripcion
        total = 0
        for mat in self._matriculas:
            for inscripcion in mat.inscripciones:
                if inscripcion.estado == EstadoInscripcion.APROBADA.value:
                    total += inscripcion.curso.materia.creditos
        return total

    def info_completa(self) -> str:
        """Retorna la información completa del estudiante."""
        base = super().info_completa()
        return (
            f"{base}\n"
            f"--- Información Académica ---\n"
            f"Matrícula: {self._matricula}\n"
            f"Carrera: {self._carrera}\n"
            f"Estado: {self._estado.capitalize()}\n"
            f"Fecha de Ingreso: {self._fecha_ingreso}\n"
            f"Créditos Aprobados: {self.obtener_total_creditos_aprobados()}\n"
            f"Promedio General: {self.obtener_promedio_general():.2f}\n"
            f"Solvente: {'Sí' if self.esta_solvente() else 'No'}"
        )

    def __str__(self) -> str:
        return (
            f"Estudiante: {self.nombre_completo} | "
            f"Matrícula: {self._matricula} | "
            f"Carrera: {self._carrera} | "
            f"Estado: {self._estado.capitalize()}"
        )

    def __repr__(self) -> str:
        return (
            f"Estudiante(nombre='{self._nombre}', apellido='{self._apellido}', "
            f"matricula='{self._matricula}', carrera='{self._carrera}')"
        )
