import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from hotel import Hotel, formato_pesos


class VentanaSalida(tk.Toplevel):
    """Registra la salida de un huésped: calcula los días de alojamiento y el total a pagar.
    Layout: grid."""

    def __init__(self, padre, hotel: Hotel, numero_habitacion: int):
        super().__init__(padre)
        self._hotel = hotel
        self._habitacion = hotel.buscar_habitacion(numero_habitacion)
        huesped = self._habitacion.get_huesped()
        self.title("Salida huéspedes")
        self.geometry("360x280")
        self.resizable(False, False)

        self._fecha_salida = tk.StringVar()
        self._dias = tk.StringVar(value="Cantidad de días:")
        self._total = tk.StringVar(value="Total: $")

        f = ttk.Frame(self, padding=12)
        f.pack(fill="both", expand=True)
        ttk.Label(f, text=f"Habitación: {numero_habitacion}", font=("Segoe UI", 9, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Label(f, text=f"Huésped: {huesped.get_nombres()} {huesped.get_apellidos()}").grid(row=1, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Label(f, text=f"Fecha de ingreso: {huesped.get_fecha_ingreso().isoformat()}").grid(row=2, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Label(f, text="Fecha de salida (aaaa-mm-dd):").grid(row=3, column=0, sticky="w", pady=3)
        ttk.Entry(f, textvariable=self._fecha_salida, width=12).grid(row=3, column=1, sticky="w", pady=3, padx=(8, 0))
        ttk.Label(f, textvariable=self._dias).grid(row=4, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Label(f, textvariable=self._total).grid(row=5, column=0, columnspan=2, sticky="w", pady=3)

        botones = ttk.Frame(f)
        botones.grid(row=6, column=0, columnspan=2, pady=(12, 0))
        ttk.Button(botones, text="Calcular", command=self._calcular).pack(side="left", padx=6)
        # El botón Registrar salida empieza deshabilitado hasta que se calcule con una fecha válida
        self._boton_registrar = ttk.Button(botones, text="Registrar salida", command=self._registrar_salida, state="disabled")
        self._boton_registrar.pack(side="left", padx=6)

    def _calcular(self):
        self._boton_registrar.config(state="disabled")
        self._dias.set("Cantidad de días:")
        self._total.set("Total: $")
        try:
            fecha_salida = date.fromisoformat(self._fecha_salida.get().strip())
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado", parent=self)
            return
        huesped = self._habitacion.get_huesped()
        if fecha_salida <= huesped.get_fecha_ingreso():
            messagebox.showerror("Error", "La fecha de salida debe ser posterior a la fecha de ingreso", parent=self)
            return
        huesped.set_fecha_salida(fecha_salida)
        self._dias.set(f"Cantidad de días: {huesped.obtener_dias_alojamiento()}")
        self._total.set(f"Total: ${formato_pesos(self._habitacion.calcular_total())}")
        self._boton_registrar.config(state="normal")

    def _registrar_salida(self):
        self._hotel.registrar_salida(self._habitacion.get_numero())
        messagebox.showinfo("Mensaje", "Se ha registrado la salida del huésped", parent=self)
        self.destroy()
