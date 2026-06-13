"""
Módulo que define la clase Profesor.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from modelos.persona import Persona
from modelos.enums import TipoContrato, TituloAcademico
from modelos.excepciones import DatoInvalidoError

if TYPE_CHECKING:
    from modelos.curso import Curso


class Profesor(Persona):
    """
    Representa a un profesor o docente de la universidad.
    Hereda de Persona y agrega atributos profesionales como especialidad,
    título académico y tipo de contrato.
    """

    # Se usarán Enums: TipoContrato y TituloAcademico

    def __init__(
        self,
        nombre: str,
        apellido: str,
        documento_identidad: str,
        email: str,
        fecha_nacimiento: date,
        codigo_empleado: str,
        especialidad: str,
        titulo_academico: str,
        tipo_contrato: str = "tiempo_completo",
        telefono: str = "",
        direccion: str = ""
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
        self._codigo_empleado = codigo_empleado
        self._especialidad = especialidad
        self.titulo_academico = titulo_academico  # Usa setter con validación
        self.tipo_contrato = tipo_contrato  # Usa setter con validación
        self._cursos_asignados: list[Curso] = []

    # --- Propiedades ---

    @property
    def codigo_empleado(self) -> str:
        """Código de empleado del profesor."""
        return self._codigo_empleado

    @codigo_empleado.setter
    def codigo_empleado(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El código de empleado no puede estar vacío.")
        self._codigo_empleado = valor.strip()

    @property
    def especialidad(self) -> str:
        """Área de especialidad del profesor."""
        return self._especialidad

    @especialidad.setter
    def especialidad(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("La especialidad no puede estar vacía.")
        self._especialidad = valor.strip()

    @property
    def titulo_academico(self) -> str:
        """Título académico más alto obtenido."""
        return self._titulo_academico

    @titulo_academico.setter
    def titulo_academico(self, valor: str | TituloAcademico) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = TituloAcademico(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Título académico '{valor}' no válido. "
                    f"Títulos permitidos: {', '.join(e.value for e in TituloAcademico)}"
                )
        self._titulo_academico = valor.value

    @property
    def tipo_contrato(self) -> str:
        """Tipo de contrato (tiempo_completo, medio_tiempo, catedratico)."""
        return self._tipo_contrato

    @tipo_contrato.setter
    def tipo_contrato(self, valor: str | TipoContrato) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = TipoContrato(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Tipo de contrato '{valor}' no válido. "
                    f"Tipos permitidos: {', '.join(e.value for e in TipoContrato)}"
                )
        self._tipo_contrato = valor.value

    @property
    def cursos_asignados(self) -> list["Curso"]:
        """Lista de cursos asignados al profesor."""
        return self._cursos_asignados.copy()

    # --- Métodos ---

    def asignar_curso(self, curso: "Curso") -> None:
        """Asigna un curso al profesor."""
        if curso in self._cursos_asignados:
            from modelos.excepciones import ReglaNegocioError
            raise ReglaNegocioError(
                f"El curso '{curso.codigo_curso}' ya está asignado al profesor."
            )
        self._cursos_asignados.append(curso)

    def remover_curso(self, curso: "Curso") -> None:
        """Remueve un curso de la lista de cursos asignados."""
        if curso not in self._cursos_asignados:
            from modelos.excepciones import ReglaNegocioError
            raise ReglaNegocioError(
                f"El curso '{curso.codigo_curso}' no está asignado al profesor."
            )
        self._cursos_asignados.remove(curso)

    def obtener_carga_horaria(self) -> int:
        """
        Calcula la carga horaria semanal del profesor en minutos,
        sumando la duración de todos sus cursos asignados.
        """
        total_minutos = 0
        for curso in self._cursos_asignados:
            if curso.horario is not None:
                total_minutos += curso.horario.duracion_minutos()
        return total_minutos

    def obtener_cantidad_cursos(self) -> int:
        """Retorna la cantidad de cursos asignados."""
        return len(self._cursos_asignados)

    def info_completa(self) -> str:
        """Retorna la información completa del profesor."""
        base = super().info_completa()
        carga = self.obtener_carga_horaria()
        horas = carga // 60
        minutos = carga % 60
        return (
            f"{base}\n"
            f"--- Información Profesional ---\n"
            f"Código Empleado: {self._codigo_empleado}\n"
            f"Especialidad: {self._especialidad}\n"
            f"Título Académico: {self._titulo_academico.capitalize()}\n"
            f"Tipo de Contrato: {self._tipo_contrato.replace('_', ' ').capitalize()}\n"
            f"Cursos Asignados: {self.obtener_cantidad_cursos()}\n"
            f"Carga Horaria Semanal: {horas}h {minutos}min"
        )

    def __str__(self) -> str:
        return (
            f"Prof. {self.nombre_completo} | "
            f"Código: {self._codigo_empleado} | "
            f"Especialidad: {self._especialidad} | "
            f"Título: {self._titulo_academico.capitalize()}"
        )

    def __repr__(self) -> str:
        return (
            f"Profesor(nombre='{self._nombre}', apellido='{self._apellido}', "
            f"codigo_empleado='{self._codigo_empleado}')"
        )
