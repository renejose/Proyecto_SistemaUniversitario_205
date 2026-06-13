"""
Módulo que define la clase Materia.
"""

from __future__ import annotations


class Materia:
    """
    Representa una asignatura o materia del plan de estudios universitario.
    Contiene información sobre créditos, descripción y prerequisitos.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        creditos: int,
        descripcion: str = "",
        prerequisitos: list["Materia"] | None = None
    ) -> None:
        self._codigo = codigo
        self._nombre = nombre
        self.creditos = creditos  # Usa setter con validación
        self._descripcion = descripcion
        self._prerequisitos: list["Materia"] = prerequisitos if prerequisitos is not None else []

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único de la materia (ej: 'MAT-101')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código de la materia no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Nombre de la materia."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre de la materia no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def creditos(self) -> int:
        """Número de créditos que otorga la materia."""
        return self._creditos

    @creditos.setter
    def creditos(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"Los créditos deben ser mayores a 0. Valor recibido: {valor}")
        self._creditos = valor

    @property
    def descripcion(self) -> str:
        """Descripción del contenido de la materia."""
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        self._descripcion = valor.strip()

    @property
    def prerequisitos(self) -> list["Materia"]:
        """Lista de materias que son prerequisito de esta."""
        return self._prerequisitos.copy()

    # --- Métodos ---

    def agregar_prerequisito(self, materia: "Materia") -> None:
        """
        Agrega una materia como prerequisito.
        No permite agregar la misma materia como su propio prerequisito.
        """
        if materia is self:
            raise ValueError("Una materia no puede ser prerequisito de sí misma.")
        if materia in self._prerequisitos:
            raise ValueError(
                f"La materia '{materia.nombre}' ya es un prerequisito de '{self._nombre}'."
            )
        self._prerequisitos.append(materia)

    def remover_prerequisito(self, materia: "Materia") -> None:
        """Remueve una materia de la lista de prerequisitos."""
        if materia not in self._prerequisitos:
            raise ValueError(
                f"La materia '{materia.nombre}' no es un prerequisito de '{self._nombre}'."
            )
        self._prerequisitos.remove(materia)

    def tiene_prerequisitos(self) -> bool:
        """Verifica si la materia tiene prerequisitos."""
        return len(self._prerequisitos) > 0

    def cumple_prerequisitos(self, materias_aprobadas: list["Materia"]) -> bool:
        """
        Verifica si una lista de materias aprobadas cumple con
        todos los prerequisitos de esta materia.
        """
        return all(prereq in materias_aprobadas for prereq in self._prerequisitos)

    def __str__(self) -> str:
        prereqs = ", ".join(p.codigo for p in self._prerequisitos) if self._prerequisitos else "Ninguno"
        return (
            f"[{self._codigo}] {self._nombre} | "
            f"Créditos: {self._creditos} | "
            f"Prerequisitos: {prereqs}"
        )

    def __repr__(self) -> str:
        return (
            f"Materia(codigo='{self._codigo}', nombre='{self._nombre}', "
            f"creditos={self._creditos})"
        )
