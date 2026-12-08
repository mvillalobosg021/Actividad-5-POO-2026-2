from habitacion import Habitacion
from huesped import Huesped


def formato_pesos(valor: float) -> str:
    """Da formato colombiano a un número entero: 640000 -> '640.000'."""
    return f"{valor:,.0f}".replace(",", ".")


class Hotel:
    """Hotel con diez habitaciones simples.
    Habitaciones 1 a 5: $120.000 por día. Habitaciones 6 a 10: $160.000 por día."""

    NUMERO_HABITACIONES = 10

    def __init__(self):
        self._lista_habitaciones: list[Habitacion] = []
        for i in range(1, Hotel.NUMERO_HABITACIONES + 1):
            precio = 120000 if i <= 5 else 160000
            self._lista_habitaciones.append(Habitacion(i, True, precio))

    def get_lista_habitaciones(self) -> list[Habitacion]:
        return self._lista_habitaciones

    def buscar_habitacion(self, numero: int) -> Habitacion | None:
        """Devuelve la habitación con ese número, o None si no existe."""
        for h in self._lista_habitaciones:
            if h.get_numero() == numero:
                return h
        return None

    def buscar_habitacion_ocupada(self, numero: int) -> bool:
        """Devuelve True si la habitación existe y está ocupada."""
        h = self.buscar_habitacion(numero)
        return h is not None and not h.is_disponible()

    def registrar_ingreso(self, numero: int, huesped: Huesped) -> None:
        h = self.buscar_habitacion(numero)
        h.set_huesped(huesped)
        h.set_disponible(False)

    def registrar_salida(self, numero: int) -> None:
        h = self.buscar_habitacion(numero)
        h.set_huesped(None)
        h.set_disponible(True)
