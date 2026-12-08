import tkinter as tk
from tkinter import ttk

from lista_empleados import ListaEmpleados, formato_pesos


class VentanaNomina(tk.Toplevel):
    """Muestra en una tabla el nombre, apellidos y sueldo de cada empleado,
    y debajo el total de la nómina mensual."""

    def __init__(self, padre, lista: ListaEmpleados):
        super().__init__(padre)
        self.title("Nómina de Empleados")
        self.geometry("440x300")
        self.resizable(False, False)

        marco = ttk.Frame(self, padding=10)
        marco.pack(fill="both", expand=True)

        ttk.Label(marco, text="Lista de empleados:").pack(anchor="w")

        # Treeview es la "tabla" de tkinter
        columnas = ("NOMBRE", "APELLIDOS", "SUELDO")
        tabla = ttk.Treeview(marco, columns=columnas, show="headings", height=8)
        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=130, anchor="e" if col == "SUELDO" else "w")
        for fila in lista.obtener_matriz():
            tabla.insert("", "end", values=fila)
        tabla.pack(fill="both", expand=True, pady=5)

        total = formato_pesos(lista.calcular_total_nomina())
        ttk.Label(marco, text=f"Total nómina mensual = ${total}",
                  font=("Segoe UI", 10, "bold")).pack(anchor="w")
