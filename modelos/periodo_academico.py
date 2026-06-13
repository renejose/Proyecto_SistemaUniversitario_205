"""
Módulo que define la clase PeriodoAcademico.
"""

from datetime import date

from modelos.enums import EstadoPeriodo
from modelos.excepciones import DatoInvalidoError, TransicionEstadoError


class PeriodoAcademico:
    """
    Representa un ciclo o periodo académico (semestre, trimestre, cuatrimestre)
    dentro del calendario universitario.
    """

    # EstadoPeriodo se usará en lugar de ESTADOS_VALIDOS

    def __init__(
        self,
        codigo: str,
        nombre: str,
        fecha_inicio: date,
        fecha_fin: date,
        estado: str | EstadoPeriodo = EstadoPeriodo.PLANIFICACION
    ) -> None:
        self._codigo = codigo
        self._nombre = nombre
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._validar_fechas()
        self.estado = estado  # Usa setter con validación

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único del periodo (ej: '2026-I')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El código del periodo no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Nombre descriptivo del periodo (ej: 'Primer Semestre 2026')."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El nombre del periodo no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def fecha_inicio(self) -> date:
        """Fecha de inicio del periodo académico."""
        return self._fecha_inicio

    @fecha_inicio.setter
    def fecha_inicio(self, valor: date) -> None:
        self._fecha_inicio = valor
        if hasattr(self, '_fecha_fin'):
            self._validar_fechas()

    @property
    def fecha_fin(self) -> date:
        """Fecha de finalización del periodo académico."""
        return self._fecha_fin

    @fecha_fin.setter
    def fecha_fin(self, valor: date) -> None:
        self._fecha_fin = valor
        if hasattr(self, '_fecha_inicio'):
            self._validar_fechas()

    @property
    def estado(self) -> str:
        """Estado del periodo (planificacion, activo, finalizado)."""
        return self._estado

    @estado.setter
    def estado(self, valor: str | EstadoPeriodo) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = EstadoPeriodo(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Estado '{valor}' no válido. "
                    f"Estados permitidos: {', '.join(e.value for e in EstadoPeriodo)}"
                )
        self._estado = valor.value

    # --- Métodos ---

    def _validar_fechas(self) -> None:
        """Valida que la fecha de inicio sea anterior a la fecha de fin."""
        if self._fecha_inicio >= self._fecha_fin:
            raise DatoInvalidoError(
                f"La fecha de inicio ({self._fecha_inicio}) debe ser anterior "
                f"a la fecha de fin ({self._fecha_fin})."
            )

    def duracion_dias(self) -> int:
        """Retorna la duración del periodo en días."""
        return (self._fecha_fin - self._fecha_inicio).days

    def esta_activo(self) -> bool:
        """Verifica si el periodo está actualmente activo."""
        return self._estado == EstadoPeriodo.ACTIVO.value

    def activar(self) -> None:
        """Cambia el estado del periodo a activo."""
        if self._estado == EstadoPeriodo.FINALIZADO.value:
            raise TransicionEstadoError("No se puede activar un periodo que ya fue finalizado.")
        self._estado = EstadoPeriodo.ACTIVO.value

    def finalizar(self) -> None:
        """Cambia el estado del periodo a finalizado."""
        if self._estado != EstadoPeriodo.ACTIVO.value:
            raise TransicionEstadoError("Solo se puede finalizar un periodo activo.")
        self._estado = EstadoPeriodo.FINALIZADO.value

    def __str__(self) -> str:
        return (
            f"{self._nombre} ({self._codigo}) | "
            f"{self._fecha_inicio} a {self._fecha_fin} | "
            f"Estado: {self._estado.capitalize()} | "
            f"Duración: {self.duracion_dias()} días"
        )

    def __repr__(self) -> str:
        return (
            f"PeriodoAcademico(codigo='{self._codigo}', nombre='{self._nombre}', "
            f"estado='{self._estado}')"
        )
