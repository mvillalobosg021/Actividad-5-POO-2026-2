from enum import Enum


class TipoCargo(Enum):
    """Enumeración con los tipos de cargo que puede tener un empleado."""
    DIRECTIVO = "Directivo"
    ESTRATEGICO = "Estratégico"
    OPERATIVO = "Operativo"

    def __str__(self):
        return self.value
