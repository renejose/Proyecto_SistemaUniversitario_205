"""
Módulo que define la clase Pago.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from modelos.concepto_pago import ConceptoPago
from modelos.enums import EstadoPago, MetodoPago
from modelos.excepciones import DatoInvalidoError, MontoInvalidoError, TransicionEstadoError

if TYPE_CHECKING:
    from modelos.estudiante import Estudiante
    from modelos.matricula import Matricula


class Pago:
    """
    Representa un pago realizado por un estudiante.
    Registra la transacción con su concepto, monto, método de pago y estado.
    """

    # EstadoPago y MetodoPago se usarán en lugar de tuplas de strings

    def __init__(
        self,
        numero_recibo: str,
        estudiante: "Estudiante",
        concepto: ConceptoPago,
        monto: float | Decimal,
        metodo_pago: str | MetodoPago,
        matricula: "Matricula | None" = None,
        fecha_pago: date | None = None,
        estado: str | EstadoPago = EstadoPago.PENDIENTE,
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

    # --- Propiedades ---

    @property
    def numero_recibo(self) -> str:
        """Número único de recibo."""
        return self._numero_recibo

    @numero_recibo.setter
    def numero_recibo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El número de recibo no puede estar vacío.")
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
    def monto(self) -> Decimal:
        """Monto del pago."""
        return self._monto

    @monto.setter
    def monto(self, valor: float | Decimal) -> None:
        valor_decimal = Decimal(str(valor))
        if valor_decimal <= 0:
            raise MontoInvalidoError(f"El monto debe ser mayor a 0. Valor recibido: {valor_decimal}")
        self._monto = valor_decimal

    @property
    def metodo_pago(self) -> str:
        """Método de pago utilizado (efectivo, tarjeta, transferencia, cheque)."""
        return self._metodo_pago

    @metodo_pago.setter
    def metodo_pago(self, valor: str | MetodoPago) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = MetodoPago(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Método de pago '{valor}' no válido. "
                    f"Métodos permitidos: {', '.join(e.value for e in MetodoPago)}"
                )
        self._metodo_pago = valor.value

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
    def estado(self, valor: str | EstadoPago) -> None:
        if isinstance(valor, str):
            valor = valor.strip().lower()
            try:
                valor = EstadoPago(valor)
            except ValueError:
                raise DatoInvalidoError(
                    f"Estado '{valor}' no válido. "
                    f"Estados permitidos: {', '.join(e.value for e in EstadoPago)}"
                )
        self._estado = valor.value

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
        if self._estado != EstadoPago.PENDIENTE.value:
            raise TransicionEstadoError(
                f"Solo se pueden aprobar pagos pendientes. "
                f"Estado actual: {self._estado}"
            )
        self._estado = EstadoPago.APROBADO.value

    def rechazar(self) -> None:
        """Rechaza el pago."""
        if self._estado != EstadoPago.PENDIENTE.value:
            raise TransicionEstadoError(
                f"Solo se pueden rechazar pagos pendientes. "
                f"Estado actual: {self._estado}"
            )
        self._estado = EstadoPago.RECHAZADO.value

    def anular(self) -> None:
        """Anula un pago previamente aprobado."""
        if self._estado != EstadoPago.APROBADO.value:
            raise TransicionEstadoError(
                f"Solo se pueden anular pagos aprobados. "
                f"Estado actual: {self._estado}"
            )
        self._estado = EstadoPago.ANULADO.value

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
