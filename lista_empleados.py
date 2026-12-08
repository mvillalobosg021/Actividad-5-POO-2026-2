from empleado import Empleado


def formato_pesos(valor: float) -> str:
    """Da formato colombiano a un número: 4220000.5 -> '4.220.000,50'."""
    texto = f"{valor:,.2f}"                      # '4,220,000.50'
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


class ListaEmpleados:
    """Guarda los empleados de la empresa y hace los cálculos de la nómina."""

    def __init__(self):
        self._lista: list[Empleado] = []

    def agregar_empleado(self, empleado: Empleado) -> None:
        self._lista.append(empleado)

    def cantidad_empleados(self) -> int:
        return len(self._lista)

    def calcular_total_nomina(self) -> float:
        """Suma el salario mensual de todos los empleados."""
        total = 0
        for e in self._lista:
            total += e.calcular_nomina()
        return total

    def obtener_matriz(self) -> list[tuple]:
        """Devuelve (nombre, apellidos, sueldo) de cada empleado para llenar la tabla."""
        return [(e.get_nombre(), e.get_apellidos(), formato_pesos(e.calcular_nomina()))
                for e in self._lista]

    def convertir_texto(self) -> str:
        """Convierte la lista de empleados a texto para guardarla en el archivo."""
        lineas = ["NÓMINA DE EMPLEADOS", "===================", ""]
        for e in self._lista:
            lineas += [
                f"Nombre: {e.get_nombre()}",
                f"Apellidos: {e.get_apellidos()}",
                f"Cargo: {e.get_cargo()}",
                f"Género: {e.get_genero()}",
                f"Salario por día: {formato_pesos(e.get_salario_dia())}",
                f"Días trabajados: {e.get_dias_trabajados()}",
                f"Otros ingresos: {formato_pesos(e.get_otros_ingresos())}",
                f"Pagos por salud: {formato_pesos(e.get_pagos_salud())}",
                f"Aportes pensiones: {formato_pesos(e.get_aporte_pensiones())}",
                f"Salario mensual: {formato_pesos(e.calcular_nomina())}",
                "-------------------",
            ]
        lineas.append(f"\nTotal nómina mensual: ${formato_pesos(self.calcular_total_nomina())}")
        return "\n".join(lineas)
