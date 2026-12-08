import tkinter as tk
from tkinter import ttk, messagebox

from empleado import Empleado
from lista_empleados import ListaEmpleados
from tipo_cargo import TipoCargo
from tipo_genero import TipoGenero


class VentanaAgregarEmpleado(tk.Toplevel):
    """Formulario para agregar un empleado. Usa cuadros de diálogo (messagebox)
    para avisar si el empleado se agregó o si hay un error en los datos."""

    def __init__(self, padre, lista: ListaEmpleados):
        super().__init__(padre)
        self._lista = lista
        self.title("Agregar Empleado")
        self.geometry("400x400")
        self.resizable(False, False)

        # Variables que guardan lo que el usuario escribe o selecciona
        self._nombre = tk.StringVar()
        self._apellidos = tk.StringVar()
        self._cargo = tk.StringVar(value=str(TipoCargo.DIRECTIVO))
        self._genero = tk.StringVar(value=str(TipoGenero.MASCULINO))
        self._salario_dia = tk.StringVar()
        self._dias = tk.StringVar(value="30")
        self._otros_ingresos = tk.StringVar()
        self._pagos_salud = tk.StringVar()
        self._aportes = tk.StringVar()

        formulario = ttk.Frame(self, padding=12)
        formulario.pack(fill="both", expand=True)

        filas = [
            ("Nombre:", ttk.Entry(formulario, textvariable=self._nombre)),
            ("Apellidos:", ttk.Entry(formulario, textvariable=self._apellidos)),
            ("Cargo:", ttk.Combobox(formulario, textvariable=self._cargo, state="readonly",
                                    values=[str(c) for c in TipoCargo])),
            ("Género:", self._crear_radios(formulario)),
            ("Salario por día:", ttk.Entry(formulario, textvariable=self._salario_dia)),
            ("Días trabajados al mes:", ttk.Spinbox(formulario, from_=1, to=31, textvariable=self._dias,
                                                     state="readonly", width=8)),
            ("Otros ingresos:", ttk.Entry(formulario, textvariable=self._otros_ingresos)),
            ("Pagos por salud:", ttk.Entry(formulario, textvariable=self._pagos_salud)),
            ("Aportes pensiones:", ttk.Entry(formulario, textvariable=self._aportes)),
        ]
        # grid: organiza las etiquetas y los campos en filas y columnas
        for i, (texto, campo) in enumerate(filas):
            ttk.Label(formulario, text=texto).grid(row=i, column=0, sticky="w", pady=5)
            campo.grid(row=i, column=1, sticky="ew", pady=5, padx=(10, 0))
        formulario.columnconfigure(1, weight=1)

        botones = ttk.Frame(self, padding=(0, 0, 0, 12))
        botones.pack()
        ttk.Button(botones, text="Agregar", command=self._agregar_empleado).pack(side="left", padx=8)
        ttk.Button(botones, text="Borrar", command=self._limpiar_campos).pack(side="left", padx=8)

    def _crear_radios(self, padre):
        marco = ttk.Frame(padre)
        for g in TipoGenero:
            ttk.Radiobutton(marco, text=str(g), value=str(g), variable=self._genero).pack(side="left", padx=(0, 10))
        return marco

    def _agregar_empleado(self):
        try:
            nombre = self._nombre.get().strip()
            apellidos = self._apellidos.get().strip()
            if not nombre or not apellidos:
                raise ValueError("campo vacío")
            cargo = TipoCargo(self._cargo.get())
            genero = TipoGenero(self._genero.get())
            salario_dia = float(self._salario_dia.get())
            dias = int(self._dias.get())
            otros = float(self._otros_ingresos.get())
            salud = float(self._pagos_salud.get())
            aportes = float(self._aportes.get())
            if min(salario_dia, otros, salud, aportes) < 0:
                raise ValueError("número negativo")
        except ValueError:
            # Cuadro de diálogo de ERROR
            messagebox.showerror("Error", "Campo nulo o error en formato de numero", parent=self)
            return

        self._lista.agregar_empleado(Empleado(nombre, apellidos, cargo, genero,
                                              salario_dia, dias, otros, salud, aportes))
        # Cuadro de diálogo de INFORMACIÓN
        messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
        self._limpiar_campos()

    def _limpiar_campos(self):
        for var in (self._nombre, self._apellidos, self._salario_dia,
                    self._otros_ingresos, self._pagos_salud, self._aportes):
            var.set("")
        self._cargo.set(str(TipoCargo.DIRECTIVO))
        self._genero.set(str(TipoGenero.MASCULINO))
        self._dias.set("30")
