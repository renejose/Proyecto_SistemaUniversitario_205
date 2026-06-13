"""
Módulo que define la clase Pago.
"""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

from modelos.concepto_pago import ConceptoPago

if TYPE_CHECKING:
    from modelos.estudiante import Estudiante
    from modelos.matricula import Matricula


class Pago:
    """
    Representa un pago realizado por un estudiante.
    Registra la transacción con su concepto, monto, método de pago y estado.
    """

    ESTADOS_VALIDOS = ("pendiente", "aprobado", "rechazado", "anulado")
    METODOS_PAGO_VALIDOS = ("efectivo", "tarjeta", "transferencia", "cheque")

    def __init__(
        self,
        numero_recibo: str,
        estudiante: "Estudiante",
        concepto: ConceptoPago,
        monto: float,
        metodo_pago: str,
        matricula: "Matricula | None" = None,
        fecha_pago: date | None = None,
        estado: str = "pendiente",
        referencia: str = ""
    ) -> None:
        self._numero_recibo = numero_recibo
        self._estudiante = estudiante
        self._concepto = concepto
        self.monto = monto  # Usa setter con validación
        self.metodo_pago = metodo_pago  # Usa setter con validación
        self._matricula = matricula
        self._fecha_pago = fecha_pago or date.today()
        self.estado = estado  # Usa setter con validación
        self._referencia = referencia

        # Registrar el pago en la matrícula si existe
        if matricula is not None:
            matricula.agregar_pago(self)

    # --- Propiedades ---

    @property
    def numero_recibo(self) -> str:
        """Número único de recibo."""
        return self._numero_recibo

    @numero_recibo.setter
    def numero_recibo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El número de recibo no puede estar vacío.")
        self._numero_recibo = valor.strip()

    @property
    def estudiante(self) -> "Estudiante":
        """Estudiante que realizó el pago."""
        return self._estudiante

    @property
    def concepto(self) -> ConceptoPago:
        """Concepto del pago."""
        return self._concepto

    @property
    def monto(self) -> float:
        """Monto del pago."""
        return self._monto

    @monto.setter
    def monto(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(f"El monto debe ser mayor a 0. Valor recibido: {valor}")
        self._monto = float(valor)

    @property
    def metodo_pago(self) -> str:
        """Método de pago utilizado (efectivo, tarjeta, transferencia, cheque)."""
        return self._metodo_pago

    @metodo_pago.setter
    def metodo_pago(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor not in self.METODOS_PAGO_VALIDOS:
            raise ValueError(
                f"Método de pago '{valor}' no válido. "
                f"Métodos permitidos: {', '.join(self.METODOS_PAGO_VALIDOS)}"
            )
        self._metodo_pago = valor

    @property
    def matricula(self) -> "Matricula | None":
        """Matrícula asociada al pago (puede ser None para pagos independientes)."""
        return self._matricula

    @property
    def fecha_pago(self) -> date:
        """Fecha en que se realizó el pago."""
        return self._fecha_pago

    @property
    def estado(self) -> str:
        """Estado del pago (pendiente, aprobado, rechazado, anulado)."""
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
    def referencia(self) -> str:
        """Número de referencia bancaria o comprobante."""
        return self._referencia

    @referencia.setter
    def referencia(self, valor: str) -> None:
        self._referencia = valor.strip()

    # --- Métodos ---

    def aprobar(self) -> None:
        """Aprueba el pago (cambia estado a aprobado)."""
        if self._estado != "pendiente":
            raise ValueError(
                f"Solo se pueden aprobar pagos pendientes. "
                f"Estado actual: {self._estado}"
            )
        self._estado = "aprobado"

    def rechazar(self) -> None:
        """Rechaza el pago."""
        if self._estado != "pendiente":
            raise ValueError(
                f"Solo se pueden rechazar pagos pendientes. "
                f"Estado actual: {self._estado}"
            )
        self._estado = "rechazado"

    def anular(self) -> None:
        """Anula un pago previamente aprobado."""
        if self._estado != "aprobado":
            raise ValueError(
                f"Solo se pueden anular pagos aprobados. "
                f"Estado actual: {self._estado}"
            )
        self._estado = "anulado"

    def __str__(self) -> str:
        matricula_str = self._matricula.codigo if self._matricula else "Sin matrícula"
        return (
            f"Recibo #{self._numero_recibo} | "
            f"Estudiante: {self._estudiante.nombre_completo} | "
            f"Concepto: {self._concepto.nombre} | "
            f"Monto: ${self._monto:,.2f} | "
            f"Método: {self._metodo_pago.capitalize()} | "
            f"Estado: {self._estado.capitalize()} | "
            f"Matrícula: {matricula_str}"
        )

    def __repr__(self) -> str:
        return (
            f"Pago(numero_recibo='{self._numero_recibo}', "
            f"monto={self._monto}, estado='{self._estado}')"
        )
