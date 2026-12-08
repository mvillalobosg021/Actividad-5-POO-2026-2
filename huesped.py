from datetime import date


class Huesped:
    """Huésped del hotel con sus datos personales y sus fechas de ingreso y salida."""

    def __init__(self, nombres: str, apellidos: str, documento_identidad: int):
        self._nombres = nombres
        self._apellidos = apellidos
        self._documento_identidad = documento_identidad
        self._fecha_ingreso: date | None = None
        self._fecha_salida: date | None = None

    def get_nombres(self) -> str:
        return self._nombres

    def get_apellidos(self) -> str:
        return self._apellidos

    def get_documento_identidad(self) -> int:
        return self._documento_identidad

    def get_fecha_ingreso(self) -> date:
        return self._fecha_ingreso

    def set_fecha_ingreso(self, fecha: date) -> None:
        self._fecha_ingreso = fecha

    def get_fecha_salida(self) -> date:
        return self._fecha_salida

    def set_fecha_salida(self, fecha: date) -> None:
        self._fecha_salida = fecha

    def obtener_dias_alojamiento(self) -> int:
        """Días entre la fecha de ingreso y la fecha de salida."""
        return (self._fecha_salida - self._fecha_ingreso).days
