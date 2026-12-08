import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from hotel import Hotel
from huesped import Huesped


class VentanaIngreso(tk.Toplevel):
    """Registra el ingreso de un huésped a una habitación.
    Layout: grid (etiquetas en la columna 0 y campos en la columna 1)."""

    def __init__(self, padre, hotel: Hotel, numero_habitacion: int):
        super().__init__(padre)
        self._hotel = hotel
        self._numero = numero_habitacion
        self.title("Ingreso")
        self.geometry("330x270")
        self.resizable(False, False)

        self._fecha = tk.StringVar(value=date.today().isoformat())
        self._nombre = tk.StringVar()
        self._apellidos = tk.StringVar()
        self._documento = tk.StringVar()

        f = ttk.Frame(self, padding=12)
        f.pack(fill="both", expand=True)
        negrita = ("Segoe UI", 9, "bold")
        ttk.Label(f, text=f"Habitación: {numero_habitacion}", font=negrita).grid(row=0, column=0, columnspan=2, sticky="w", pady=3)
        ttk.Label(f, text="Fecha (aaaa-mm-dd):").grid(row=1, column=0, sticky="w", pady=3)
        ttk.Entry(f, textvariable=self._fecha).grid(row=1, column=1, sticky="ew", pady=3, padx=(8, 0))
        ttk.Label(f, text="Huésped", font=negrita).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 3))
        ttk.Label(f, text="Nombre:").grid(row=3, column=0, sticky="w", pady=3)
        ttk.Entry(f, textvariable=self._nombre).grid(row=3, column=1, sticky="ew", pady=3, padx=(8, 0))
        ttk.Label(f, text="Apellidos:").grid(row=4, column=0, sticky="w", pady=3)
        ttk.Entry(f, textvariable=self._apellidos).grid(row=4, column=1, sticky="ew", pady=3, padx=(8, 0))
        ttk.Label(f, text="Doc. Identidad:").grid(row=5, column=0, sticky="w", pady=3)
        ttk.Entry(f, textvariable=self._documento).grid(row=5, column=1, sticky="ew", pady=3, padx=(8, 0))
        f.columnconfigure(1, weight=1)

        botones = ttk.Frame(f)
        botones.grid(row=6, column=0, columnspan=2, pady=(12, 0))
        ttk.Button(botones, text="Aceptar", command=self._registrar_huesped).pack(side="left", padx=6)
        ttk.Button(botones, text="Cancelar", command=self.destroy).pack(side="left", padx=6)

    def _registrar_huesped(self):
        fecha = self._fecha.get().strip()
        nombre = self._nombre.get().strip()
        apellidos = self._apellidos.get().strip()
        documento = self._documento.get().strip()
        if not (fecha and nombre and apellidos and documento):
            messagebox.showerror("Error", "Todos los campos son obligatorios", parent=self)
            return
        try:
            fecha_ingreso = date.fromisoformat(fecha)
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado", parent=self)
            return
        try:
            numero_documento = int(documento)
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de numero", parent=self)
            return

        huesped = Huesped(nombre, apellidos, numero_documento)
        huesped.set_fecha_ingreso(fecha_ingreso)
        self._hotel.registrar_ingreso(self._numero, huesped)
        messagebox.showinfo("Mensaje", "El huésped ha sido registrado", parent=self)
        self.destroy()
