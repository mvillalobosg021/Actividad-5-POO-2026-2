import tkinter as tk
from tkinter import ttk, messagebox

from hotel import Hotel, formato_pesos
from habitacion import Habitacion
from ventana_ingreso import VentanaIngreso

COLOR_DISPONIBLE = "#C6EFCE"   # verde
COLOR_OCUPADA = "#FFC7CE"      # rojo


class VentanaHabitaciones(tk.Toplevel):
    """Muestra el estado de las diez habitaciones.
    Layouts: grid (cuadrícula de 2 filas x 5 columnas) y pack (barra inferior)."""

    def __init__(self, padre, hotel: Hotel):
        super().__init__(padre)
        self._padre = padre
        self._hotel = hotel
        self.title("Habitaciones")
        self.geometry("780x290")
        self.resizable(False, False)

        cuadricula = tk.Frame(self, padx=10, pady=10)
        cuadricula.pack(fill="both", expand=True)
        for indice, habitacion in enumerate(hotel.get_lista_habitaciones()):
            fila, columna = divmod(indice, 5)          # 0-4 en la fila 0, 5-9 en la fila 1
            self._crear_panel(cuadricula, habitacion).grid(row=fila, column=columna, padx=5, pady=5, sticky="nsew")
        for c in range(5):
            cuadricula.columnconfigure(c, weight=1)

        barra = ttk.Frame(self, padding=(0, 0, 0, 10))
        barra.pack()
        ttk.Label(barra, text="Habitación a reservar:").pack(side="left", padx=5)
        self._numero = tk.StringVar(value="1")
        ttk.Spinbox(barra, from_=1, to=10, textvariable=self._numero, width=5, state="readonly").pack(side="left", padx=5)
        ttk.Button(barra, text="Aceptar", command=self._seleccionar_habitacion).pack(side="left", padx=5)

    def _crear_panel(self, padre, h: Habitacion) -> tk.Frame:
        color = COLOR_DISPONIBLE if h.is_disponible() else COLOR_OCUPADA
        panel = tk.Frame(padre, bg=color, highlightbackground="gray", highlightthickness=1, padx=8, pady=8)
        tk.Label(panel, text=f"Habitación {h.get_numero()}", bg=color, font=("Segoe UI", 10, "bold")).pack()
        tk.Label(panel, text=f"${formato_pesos(h.get_precio_dia())} / día", bg=color).pack(pady=4)
        tk.Label(panel, text="Disponible" if h.is_disponible() else "No disponible", bg=color).pack()
        return panel

    def _seleccionar_habitacion(self):
        numero = int(self._numero.get())
        if self._hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror("Error", "La habitación está ocupada", parent=self)
        else:
            VentanaIngreso(self._padre, self._hotel, numero)
            self.destroy()
