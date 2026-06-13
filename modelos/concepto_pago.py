"""
Módulo que define la clase ConceptoPago.
"""


class ConceptoPago:
    """
    Representa un concepto o tipo de cobro que maneja la universidad.
    Define qué se está cobrando y su monto base de referencia.
    """

    TIPOS_VALIDOS = ("matricula", "mensualidad", "laboratorio", "biblioteca", "graduacion", "otro")

    def __init__(
        self,
        codigo: str,
        nombre: str,
        descripcion: str,
        monto_base: float,
        tipo: str = "otro"
    ) -> None:
        self._codigo = codigo
        self._nombre = nombre
        self._descripcion = descripcion
        self.monto_base = monto_base  # Usa setter con validación
        self.tipo = tipo  # Usa setter con validación

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único del concepto de pago (ej: 'CP-MAT')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código del concepto no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Nombre del concepto de pago."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del concepto no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def descripcion(self) -> str:
        """Descripción detallada del concepto."""
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        self._descripcion = valor.strip()

    @property
    def monto_base(self) -> float:
        """Monto base de referencia para este concepto."""
        return self._monto_base

    @monto_base.setter
    def monto_base(self, valor: float) -> None:
        if valor < 0:
            raise ValueError(f"El monto base no puede ser negativo. Valor recibido: {valor}")
        self._monto_base = float(valor)

    @property
    def tipo(self) -> str:
        """Tipo de concepto (matricula, mensualidad, laboratorio, biblioteca, graduacion, otro)."""
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor not in self.TIPOS_VALIDOS:
            raise ValueError(
                f"Tipo de concepto '{valor}' no válido. "
                f"Tipos permitidos: {', '.join(self.TIPOS_VALIDOS)}"
            )
        self._tipo = valor

    def __str__(self) -> str:
        return (
            f"[{self._codigo}] {self._nombre} | "
            f"Tipo: {self._tipo.capitalize()} | "
            f"Monto Base: ${self._monto_base:,.2f}"
        )

    def __repr__(self) -> str:
        return (
            f"ConceptoPago(codigo='{self._codigo}', nombre='{self._nombre}', "
            f"tipo='{self._tipo}', monto_base={self._monto_base})"
        )
