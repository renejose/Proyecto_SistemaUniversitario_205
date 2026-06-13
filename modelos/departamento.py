"""
Módulo que define la clase Departamento.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from modelos.profesor import Profesor
    from modelos.materia import Materia


class Departamento:
    """
    Representa un departamento académico de la universidad.
    Gestiona los profesores y materias que pertenecen a él.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        director: "Profesor | None" = None
    ) -> None:
        self._codigo = codigo
        self._nombre = nombre
        self._director = director
        self._profesores: list[Profesor] = []
        self._materias: list[Materia] = []

        # Si se asigna un director, agregarlo a la lista de profesores
        if director is not None and director not in self._profesores:
            self._profesores.append(director)

    # --- Propiedades ---

    @property
    def codigo(self) -> str:
        """Código único del departamento (ej: 'DEP-CS')."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El código del departamento no puede estar vacío.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Nombre del departamento."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del departamento no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def director(self) -> "Profesor | None":
        """Director del departamento."""
        return self._director

    @director.setter
    def director(self, valor: "Profesor") -> None:
        self._director = valor
        if valor not in self._profesores:
            self._profesores.append(valor)

    @property
    def profesores(self) -> list["Profesor"]:
        """Lista de profesores del departamento."""
        return self._profesores.copy()

    @property
    def materias(self) -> list["Materia"]:
        """Lista de materias del departamento."""
        return self._materias.copy()

    # --- Métodos ---

    def agregar_profesor(self, profesor: "Profesor") -> None:
        """Agrega un profesor al departamento."""
        if profesor in self._profesores:
            raise ValueError(
                f"El profesor '{profesor.nombre_completo}' ya pertenece al departamento."
            )
        self._profesores.append(profesor)

    def remover_profesor(self, profesor: "Profesor") -> None:
        """Remueve un profesor del departamento."""
        if profesor is self._director:
            raise ValueError(
                "No se puede remover al director del departamento. "
                "Primero asigne un nuevo director."
            )
        if profesor not in self._profesores:
            raise ValueError(
                f"El profesor '{profesor.nombre_completo}' no pertenece al departamento."
            )
        self._profesores.remove(profesor)

    def agregar_materia(self, materia: "Materia") -> None:
        """Agrega una materia al departamento."""
        if materia in self._materias:
            raise ValueError(
                f"La materia '{materia.nombre}' ya pertenece al departamento."
            )
        self._materias.append(materia)

    def remover_materia(self, materia: "Materia") -> None:
        """Remueve una materia del departamento."""
        if materia not in self._materias:
            raise ValueError(
                f"La materia '{materia.nombre}' no pertenece al departamento."
            )
        self._materias.remove(materia)

    def obtener_cantidad_profesores(self) -> int:
        """Retorna la cantidad de profesores en el departamento."""
        return len(self._profesores)

    def obtener_cantidad_materias(self) -> int:
        """Retorna la cantidad de materias en el departamento."""
        return len(self._materias)

    def __str__(self) -> str:
        director_str = self._director.nombre_completo if self._director else "Sin asignar"
        return (
            f"Departamento [{self._codigo}] {self._nombre} | "
            f"Director: {director_str} | "
            f"Profesores: {self.obtener_cantidad_profesores()} | "
            f"Materias: {self.obtener_cantidad_materias()}"
        )

    def __repr__(self) -> str:
        return (
            f"Departamento(codigo='{self._codigo}', nombre='{self._nombre}')"
        )
