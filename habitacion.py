from huesped import Huesped


class Habitacion:
    """Habitación simple del hotel."""

    def __init__(self, numero: int, disponible: bool, precio_dia: float):
        self._numero = numero
        self._disponible = disponible
        self._precio_dia = precio_dia
        self._huesped: Huesped | None = None

    def get_numero(self) -> int:
        return self._numero

    def get_precio_dia(self) -> float:
        return self._precio_dia

    def is_disponible(self) -> bool:
        return self._disponible

    def set_disponible(self, disponible: bool) -> None:
        self._disponible = disponible

    def get_huesped(self) -> Huesped:
        return self._huesped

    def set_huesped(self, huesped: Huesped | None) -> None:
        self._huesped = huesped

    def calcular_total(self) -> float:
        """Total a pagar = días de alojamiento x precio por día."""
        return self._huesped.obtener_dias_alojamiento() * self._precio_dia
