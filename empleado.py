from tipo_cargo import TipoCargo
from tipo_genero import TipoGenero


class Empleado:
    """Representa un empleado con los datos necesarios para calcular su salario mensual."""

    def __init__(self, nombre: str, apellidos: str, cargo: TipoCargo, genero: TipoGenero,
                 salario_dia: float, dias_trabajados: int, otros_ingresos: float,
                 pagos_salud: float, aporte_pensiones: float):
        # Los atributos con guion bajo (_) son "privados" por convención en Python
        self._nombre = nombre
        self._apellidos = apellidos
        self._cargo = cargo
        self._genero = genero
        self._salario_dia = salario_dia
        self._dias_trabajados = dias_trabajados
        self._otros_ingresos = otros_ingresos
        self._pagos_salud = pagos_salud
        self._aporte_pensiones = aporte_pensiones

    def get_nombre(self) -> str:
        return self._nombre

    def get_apellidos(self) -> str:
        return self._apellidos

    def get_cargo(self) -> TipoCargo:
        return self._cargo

    def get_genero(self) -> TipoGenero:
        return self._genero

    def get_salario_dia(self) -> float:
        return self._salario_dia

    def get_dias_trabajados(self) -> int:
        return self._dias_trabajados

    def get_otros_ingresos(self) -> float:
        return self._otros_ingresos

    def get_pagos_salud(self) -> float:
        return self._pagos_salud

    def get_aporte_pensiones(self) -> float:
        return self._aporte_pensiones

    def calcular_nomina(self) -> float:
        """Salario mensual = (días trabajados x salario por día) + otros ingresos
        - pagos por salud - aportes a pensiones."""
        return (self._dias_trabajados * self._salario_dia + self._otros_ingresos
                - self._pagos_salud - self._aporte_pensiones)
