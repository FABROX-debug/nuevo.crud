# main.py
# ---------------------------------------------
# Arranque con LOGIN → luego Menú principal
# ---------------------------------------------

import tkinter as tk
from tkinter import ttk
from ui.login import LoginWindow
from ui.dashboard import Dashboard
from ui.citas_form import CitasForm
from ui.pacientes_form import PacientesForm
from ui.medicos_form import MedicosForm
from utils.styles import apply_styles, BACKGROUND_COLOR

class MainMenu(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.configure(bg=BACKGROUND_COLOR)
        self.master.configure(bg=BACKGROUND_COLOR)

        self.master.title("Sistema de Reserva de Citas Médicas")
        self.master.resizable(False, False)

        self.ancho = 500
        self.alto = 450
        self.centrar_ventana()

        apply_styles(self.master)
        self.crear_widgets()

    def centrar_ventana(self):
        self.master.update_idletasks()
        w = self.ancho
        h = self.alto
        sw = self.master.winfo_screenwidth()
        sh = self.master.winfo_screenheight()
        x = int((sw - w) / 2)
        y = int((sh - h) / 2)
        self.master.geometry(f"{w}x{h}+{x}+{y}")

    def crear_widgets(self):
        # Contenedor principal tipo Card
        cont = ttk.Frame(self.master, style="Card.TFrame", padding=30)
        cont.pack(expand=True, fill="both", padx=20, pady=20)

        # Título
        ttk.Label(
            cont,
            text="Bienvenido al Sistema",
            style="Subtitle.TLabel",
            justify="center"
        ).pack(pady=(0, 5))

        ttk.Label(
            cont,
            text="Reserva de Citas Médicas",
            style="Title.TLabel",
            justify="center"
        ).pack(pady=(0, 30))

        # Botones
        btn_frame = tk.Frame(cont, bg="white") # bg white porque está dentro de Card.TFrame
        btn_frame.pack(fill="x", padx=20)

        botones = [
            ("📊 Dashboard", self.abrir_dashboard, "TButton"),
            ("📅 Gestión de Citas", self.abrir_citas, "TButton"),
            ("👥 Ver Pacientes", self.abrir_pacientes, "TButton"),
            ("👨‍⚕️ Ver Médicos", self.abrir_medicos, "TButton"),
            ("🚪 Salir", self.master.destroy, "Danger.TButton")
        ]

        for texto, comando, estilo in botones:
            ttk.Button(
                btn_frame,
                text=texto,
                command=comando,
                style=estilo,
                width=30
            ).pack(pady=6, ipady=3) # ipady para hacerlos un poco más altos

    # -----------------------------
    # VENTANAS SECUNDARIAS
    # -----------------------------
    def abrir_dashboard(self):
        window = tk.Toplevel(self.master)
        Dashboard(master=window)

    def abrir_citas(self):
        window = tk.Toplevel(self.master)
        CitasForm(master=window)

    def abrir_pacientes(self):
        window = tk.Toplevel(self.master)
        PacientesForm(master=window)

    def abrir_medicos(self):
        window = tk.Toplevel(self.master)
        MedicosForm(master=window)


# ---------------------------------------------
# INICIAR LA APLICACIÓN TRAS LOGIN EXITOSO
# ---------------------------------------------
def iniciar_sistema():
    root = tk.Tk()
    MainMenu(master=root)
    root.mainloop()


# ---------------------------------------------
# Arranque inicial → LOGIN primero
# ---------------------------------------------
if __name__ == "__main__":
    login_root = tk.Tk()
    LoginWindow(master=login_root, on_login_success=iniciar_sistema)
    login_root.mainloop()
