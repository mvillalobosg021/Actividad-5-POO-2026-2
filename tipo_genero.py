from enum import Enum


class TipoGenero(Enum):
    """Enumeración con los géneros posibles de un empleado."""
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"

    def __str__(self):
        return self.value
