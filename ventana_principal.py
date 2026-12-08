import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from lista_empleados import ListaEmpleados
from ventana_agregar_empleado import VentanaAgregarEmpleado
from ventana_nomina import VentanaNomina


class VentanaPrincipal(tk.Tk):
    """Ventana principal con el menú: Agregar empleado, Calcular nómina y Guardar archivo."""

    def __init__(self):
        super().__init__()
        self._lista = ListaEmpleados()
        self.title("Nómina")
        self.geometry("300x380")
        self.resizable(False, False)

        # Barra de menú
        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=False)
        menu.add_command(label="Agregar empleado", command=self._agregar_empleado)
        menu.add_command(label="Calcular nómina", command=self._calcular_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self._guardar_archivo)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)

        ttk.Label(self, text="Sistema de Nómina", font=("Segoe UI", 15, "bold")).pack(pady=(130, 5))
        ttk.Label(self, text="Use el menú para agregar empleados,\ncalcular la nómina o guardar el archivo",
                  justify="center").pack()

    def get_lista(self) -> ListaEmpleados:
        return self._lista

    def _agregar_empleado(self):
        VentanaAgregarEmpleado(self, self._lista)

    def _calcular_nomina(self):
        if self._lista.cantidad_empleados() == 0:
            messagebox.showwarning("Advertencia", "No hay empleados registrados", parent=self)
            return
        VentanaNomina(self, self._lista)

    def _guardar_archivo(self):
        if self._lista.cantidad_empleados() == 0:
            messagebox.showwarning("Advertencia", "No hay empleados para guardar", parent=self)
            return
        # Cuadro de diálogo para escoger una carpeta
        carpeta = filedialog.askdirectory(parent=self, title="Seleccione la carpeta donde guardar la nómina")
        if not carpeta:
            return  # el usuario canceló
        ruta = os.path.join(carpeta, "Nómina.txt")
        try:
            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write(self._lista.convertir_texto())
            messagebox.showinfo("Mensaje", f"El archivo de la nómina Nómina.txt se ha creado en\n{carpeta}",
                                parent=self)
        except OSError as error:
            messagebox.showerror("Error", f"No se pudo guardar el archivo: {error}", parent=self)
