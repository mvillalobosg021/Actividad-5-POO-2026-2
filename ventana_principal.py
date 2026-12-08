import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from hotel import Hotel
from ventana_habitaciones import VentanaHabitaciones
from ventana_salida import VentanaSalida


class VentanaPrincipal(tk.Tk):
    """Ventana principal del hotel con el menú Consultar habitaciones y Salida de huéspedes.
    Layout: place (los textos se ubican en una posición relativa de la ventana)."""

    def __init__(self):
        super().__init__()
        self._hotel = Hotel()
        self.title("Hotel")
        self.geometry("300x380")
        self.resizable(False, False)

        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=False)
        menu.add_command(label="Consultar habitaciones", command=self._consultar_habitaciones)
        menu.add_command(label="Salida de huéspedes", command=self._salida_huespedes)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)

        # place: relx/rely indican la posición como fracción del ancho/alto de la ventana
        ttk.Label(self, text="Gestión del Hotel", font=("Segoe UI", 15, "bold")).place(relx=0.5, rely=0.38, anchor="center")
        ttk.Label(self, text="10 habitaciones simples\n1 a 5: $120.000 por día\n6 a 10: $160.000 por día",
                  justify="center").place(relx=0.5, rely=0.52, anchor="center")

    def get_hotel(self) -> Hotel:
        return self._hotel

    def _consultar_habitaciones(self):
        VentanaHabitaciones(self, self._hotel)

    def _salida_huespedes(self):
        """Pide el número de la habitación y, si está ocupada, abre la ventana de salida."""
        entrada = simpledialog.askstring("Salida de huéspedes", "Ingrese el número de la habitación:", parent=self)
        if entrada is None:
            return  # el usuario canceló
        try:
            numero = int(entrada.strip())
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de numero", parent=self)
            return
        if numero < 1 or numero > Hotel.NUMERO_HABITACIONES:
            messagebox.showerror("Error", "El número de habitación debe estar entre 1 y 10", parent=self)
        elif not self._hotel.buscar_habitacion_ocupada(numero):
            messagebox.showinfo("Mensaje", "La habitación ingresada no ha sido ocupada", parent=self)
        else:
            VentanaSalida(self, self._hotel, numero)
