"""
Módulo que define la clase Aula.
"""


class Aula:
    """
    Representa un espacio físico (aula, laboratorio, auditorio) dentro de la universidad.
    """

    TIPOS_VALIDOS = ("teorica", "laboratorio", "auditorio", "taller", "sala_computo")

    def __init__(
        self,
        codigo: str,
        edificio: str,
        capacidad: int,
        tipo: str = "teorica",
        equipamiento: list[str] | None = None
    ) -> None:
        self._codigo = codigo
        self._edificio = edificio
        self.capacidad = capacidad  # Usa setter con validación
        self.tipo = tipo  # Usa setter con validación
        self._equipamiento: list[str] = equipamiento if equipamiento is not None else []

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único del aula (ej: 'A-101')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código del aula no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def edificio(self) -> str:
        """Nombre del edificio donde se encuentra el aula."""
        return self._edificio

    @edificio.setter
    def edificio(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del edificio no puede estar vacío.")
        self._edificio = valor.strip()

    @property
    def capacidad(self) -> int:
        """Capacidad máxima de personas del aula."""
        return self._capacidad

    @capacidad.setter
    def capacidad(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"La capacidad debe ser mayor a 0. Valor recibido: {valor}")
        self._capacidad = valor

    @property
    def tipo(self) -> str:
        """Tipo de aula (teorica, laboratorio, auditorio, taller, sala_computo)."""
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor not in self.TIPOS_VALIDOS:
            raise ValueError(
                f"Tipo de aula '{valor}' no válido. "
                f"Tipos permitidos: {', '.join(self.TIPOS_VALIDOS)}"
            )
        self._tipo = valor

    @property
    def equipamiento(self) -> list[str]:
        """Lista de equipamiento disponible en el aula."""
        return self._equipamiento.copy()

    # --- Métodos ---

    def agregar_equipamiento(self, equipo: str) -> None:
        """Agrega un equipo a la lista de equipamiento del aula."""
        equipo = equipo.strip()
        if equipo and equipo not in self._equipamiento:
            self._equipamiento.append(equipo)

    def remover_equipamiento(self, equipo: str) -> None:
        """Remueve un equipo de la lista de equipamiento."""
        equipo = equipo.strip()
        if equipo in self._equipamiento:
            self._equipamiento.remove(equipo)

    def __str__(self) -> str:
        equipo_str = ", ".join(self._equipamiento) if self._equipamiento else "Sin equipamiento"
        return (
            f"Aula {self._codigo} | Edificio: {self._edificio} | "
            f"Capacidad: {self._capacidad} | Tipo: {self._tipo} | "
            f"Equipamiento: [{equipo_str}]"
        )

    def __repr__(self) -> str:
        return (
            f"Aula(codigo='{self._codigo}', edificio='{self._edificio}', "
            f"capacidad={self._capacidad}, tipo='{self._tipo}')"
        )
