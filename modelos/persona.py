"""
Módulo que define la clase base Persona.
"""

from datetime import date

from modelos.excepciones import DatoInvalidoError


class Persona:
    """
    Clase base que representa a una persona dentro del sistema universitario.
    Contiene los atributos comunes a estudiantes y profesores.
    """

    def __init__(
        self,
        nombre: str,
        apellido: str,
        documento_identidad: str,
        email: str,
        fecha_nacimiento: date,
        telefono: str = "",
        direccion: str = ""
    ) -> None:
        self._nombre = nombre
        self._apellido = apellido
        self._documento_identidad = documento_identidad
        self.email = email  # Usa el setter con validación
        self._fecha_nacimiento = fecha_nacimiento
        self._telefono = telefono
        self._direccion = direccion

    # --- Propiedades ---

    @property
    def nombre(self) -> str:
        """Nombre de la persona."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El nombre no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def apellido(self) -> str:
        """Apellido de la persona."""
        return self._apellido

    @apellido.setter
    def apellido(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El apellido no puede estar vacío.")
        self._apellido = valor.strip()

    @property
    def documento_identidad(self) -> str:
        """Documento de identidad único."""
        return self._documento_identidad

    @documento_identidad.setter
    def documento_identidad(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise DatoInvalidoError("El documento de identidad no puede estar vacío.")
        self._documento_identidad = valor.strip()

    @property
    def email(self) -> str:
        """Correo electrónico."""
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        if not valor or "@" not in valor:
            raise DatoInvalidoError(f"El email '{valor}' no es válido. Debe contener '@'.")
        self._email = valor.strip()

    @property
    def fecha_nacimiento(self) -> date:
        """Fecha de nacimiento."""
        return self._fecha_nacimiento

    @fecha_nacimiento.setter
    def fecha_nacimiento(self, valor: date) -> None:
        if valor > date.today():
            raise DatoInvalidoError("La fecha de nacimiento no puede ser futura.")
        self._fecha_nacimiento = valor

    @property
    def telefono(self) -> str:
        """Número de teléfono."""
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        self._telefono = valor.strip()

    @property
    def direccion(self) -> str:
        """Dirección de residencia."""
        return self._direccion

    @direccion.setter
    def direccion(self, valor: str) -> None:
        self._direccion = valor.strip()

    # --- Métodos ---

    @property
    def nombre_completo(self) -> str:
        """Retorna el nombre completo de la persona."""
        return f"{self._nombre} {self._apellido}"

    def calcular_edad(self) -> int:
        """Calcula la edad actual de la persona."""
        hoy = date.today()
        edad = hoy.year - self._fecha_nacimiento.year
        if (hoy.month, hoy.day) < (self._fecha_nacimiento.month, self._fecha_nacimiento.day):
            edad -= 1
        return edad

    def info_completa(self) -> str:
        """Retorna una cadena con la información completa de la persona."""
        return (
            f"Nombre: {self.nombre_completo}\n"
            f"Documento: {self._documento_identidad}\n"
            f"Email: {self._email}\n"
            f"Teléfono: {self._telefono}\n"
            f"Dirección: {self._direccion}\n"
            f"Fecha de Nacimiento: {self._fecha_nacimiento}\n"
            f"Edad: {self.calcular_edad()} años"
        )

    def __str__(self) -> str:
        return f"{self.nombre_completo} (Doc: {self._documento_identidad})"

    def __repr__(self) -> str:
        return (
            f"Persona(nombre='{self._nombre}', apellido='{self._apellido}', "
            f"documento_identidad='{self._documento_identidad}')"
        )
