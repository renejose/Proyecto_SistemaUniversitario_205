"""
Módulo que define la clase Calificacion.
"""

from datetime import date
from modelos.enums import TipoCalificacion
from modelos.excepciones import DatoInvalidoError


class Calificacion:
    """
    Representa una calificación o nota de una evaluación académica.
    Cada calificación tiene un tipo, valor numérico, porcentaje de ponderación,
    fecha y descripción.
    """

    # TipoCalificacion se usará en lugar de TIPOS_VALIDOS

    def __init__(
        self,
        tipo: str,
        nota: float,
        porcentaje: float,
        fecha: date,
        descripcion: str = ""
    ) -> None:
        self.tipo = tipo  # Usa setter con validación
        self.nota = nota  # Usa setter con validación
        self.porcentaje = porcentaje  # Usa setter con validación
        self.fecha = fecha  # Usa setter con validación
        self._descripcion = descripcion

    # --- Propiedades ---

    @property
    def tipo(self) -> str:
        """Tipo de evaluación (parcial, final, tarea, proyecto, laboratorio, quiz)."""
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str | TipoCalificacion) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = TipoCalificacion(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Tipo de calificación '{valor}' no válido. "
                    f"Tipos permitidos: {', '.join(e.value for e in TipoCalificacion)}"
                )
        self._tipo = valor.value

    @property
    def nota(self) -> float:
        """Valor numérico de la calificación (0 a 10)."""
        return self._nota

    @nota.setter
    def nota(self, valor: float) -> None:
        if not (0 <= valor <= 10):
            raise DatoInvalidoError(f"La nota debe estar entre 0 y 10. Valor recibido: {valor}")
        self._nota = float(valor)

    @property
    def porcentaje(self) -> float:
        """Porcentaje de ponderación de esta evaluación (0 a 100)."""
        return self._porcentaje

    @porcentaje.setter
    def porcentaje(self, valor: float) -> None:
        if not (0 < valor <= 100):
            raise DatoInvalidoError(
                f"El porcentaje debe estar entre 0 (exclusivo) y 100. Valor recibido: {valor}"
            )
        self._porcentaje = float(valor)

    @property
    def fecha(self) -> date:
        """Fecha en que se realizó la evaluación."""
        return self._fecha

    @fecha.setter
    def fecha(self, valor: date) -> None:
        if valor > date.today():
            raise DatoInvalidoError("La fecha de evaluación no puede ser futura.")
        self._fecha = valor

    @property
    def descripcion(self) -> str:
        """Descripción de la evaluación."""
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        self._descripcion = valor.strip()

    # --- Métodos ---

    def nota_ponderada(self) -> float:
        """Calcula la nota ponderada (nota × porcentaje / 100)."""
        return self._nota * self._porcentaje / 100

    def __str__(self) -> str:
        return (
            f"[{self._tipo.capitalize()}] {self._descripcion or 'Sin descripción'}: "
            f"{self._nota:.1f}/10 ({self._porcentaje}%) — {self._fecha}"
        )

    def __repr__(self) -> str:
        return (
            f"Calificacion(tipo='{self._tipo}', nota={self._nota}, "
            f"porcentaje={self._porcentaje}, fecha={self._fecha})"
        )
