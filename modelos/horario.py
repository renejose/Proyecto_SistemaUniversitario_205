"""
Módulo que define la clase Horario.
"""

from datetime import time


class Horario:
    """
    Representa un bloque horario de un curso en un día específico de la semana.
    """

    DIAS_VALIDOS = ("lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo")

    def __init__(
        self,
        dia: str,
        hora_inicio: time,
        hora_fin: time
    ) -> None:
        self.dia = dia  # Usa setter con validación
        self._hora_inicio = hora_inicio
        self._hora_fin = hora_fin
        self._validar_horas()

    # --- Propiedades ---

    @property
    def dia(self) -> str:
        """Día de la semana."""
        return self._dia

    @dia.setter
    def dia(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor not in self.DIAS_VALIDOS:
            raise ValueError(
                f"Día '{valor}' no válido. "
                f"Días permitidos: {', '.join(self.DIAS_VALIDOS)}"
            )
        self._dia = valor

    @property
    def hora_inicio(self) -> time:
        """Hora de inicio de la clase."""
        return self._hora_inicio

    @hora_inicio.setter
    def hora_inicio(self, valor: time) -> None:
        self._hora_inicio = valor
        if hasattr(self, '_hora_fin'):
            self._validar_horas()

    @property
    def hora_fin(self) -> time:
        """Hora de finalización de la clase."""
        return self._hora_fin

    @hora_fin.setter
    def hora_fin(self, valor: time) -> None:
        self._hora_fin = valor
        if hasattr(self, '_hora_inicio'):
            self._validar_horas()

    # --- Métodos ---

    def _validar_horas(self) -> None:
        """Valida que la hora de inicio sea anterior a la hora de fin."""
        if self._hora_inicio >= self._hora_fin:
            raise ValueError(
                f"La hora de inicio ({self._hora_inicio}) debe ser anterior "
                f"a la hora de fin ({self._hora_fin})."
            )

    def duracion_minutos(self) -> int:
        """Calcula la duración del bloque horario en minutos."""
        inicio_min = self._hora_inicio.hour * 60 + self._hora_inicio.minute
        fin_min = self._hora_fin.hour * 60 + self._hora_fin.minute
        return fin_min - inicio_min

    def se_solapa_con(self, otro: "Horario") -> bool:
        """Verifica si este horario se solapa con otro en el mismo día."""
        if self._dia != otro.dia:
            return False
        return self._hora_inicio < otro.hora_fin and otro.hora_inicio < self._hora_fin

    def __str__(self) -> str:
        return (
            f"{self._dia.capitalize()} "
            f"{self._hora_inicio.strftime('%H:%M')} - "
            f"{self._hora_fin.strftime('%H:%M')} "
            f"({self.duracion_minutos()} min)"
        )

    def __repr__(self) -> str:
        return (
            f"Horario(dia='{self._dia}', hora_inicio={self._hora_inicio}, "
            f"hora_fin={self._hora_fin})"
        )
