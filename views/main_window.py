import tkinter as tk
from tkinter import ttk
from views.styles import *
from views import (LoginView, PacienteView, MedicoView, CitaView,
                   MedicamentoView, RecetaView, ReporteView)

class MainWindow(tk.Tk):
    def __init__(self, controller):
        super().__init__()
        self.ctrl = controller
        self.withdraw()  # Hide until login succeeds
        self.title("Sistema de Gestión de Pacientes — UCR")
        self.configure(bg=BG_DARK)
        apply_theme(self)
        self._show_login()

    def _show_login(self):
        LoginView(self, self.ctrl.auth_service, self._on_login_success)

    def _on_login_success(self):
        self.deiconify()
        self._build_main()
        # Maximize
        try:
            self.state("zoomed")
        except Exception:
            self.geometry("1200x700")

    def _build_main(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # Sidebar
        sidebar = tk.Frame(self, bg=BG_CARD, width=200)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="🏥", font=("Segoe UI", 28),
                 bg=BG_CARD, fg=ACCENT).pack(pady=(24, 4))
        tk.Label(sidebar, text="Sistema de\nGestión", font=("Segoe UI", 11, "bold"),
                 bg=BG_CARD, fg=TEXT_PRIMARY, justify="center").pack(pady=(0, 24))

        # Separator
        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=16, pady=4)

        self.nav_buttons = {}
        nav_items = [
            ("pacientes",    "👤  Pacientes"),
            ("medicos",      "👨‍⚕️  Médicos"),
            ("citas",        "📅  Citas"),
            ("medicamentos", "💊  Medicamentos"),
            ("recetas",      "📋  Recetas"),
            ("reportes",     "📊  Reportes"),
        ]
        for key, label in nav_items:
            btn = tk.Button(
                sidebar, text=label, anchor="w",
                font=FONT_BODY, bg=BG_CARD, fg=TEXT_PRIMARY,
                activebackground=BG_INPUT, activeforeground=ACCENT,
                relief="flat", padx=18, pady=10, cursor="hand2",
                command=lambda k=key: self._navigate(k)
            )
            btn.pack(fill="x", pady=1)
            self.nav_buttons[key] = btn

        # Content area
        self.content = ttk.Frame(self, style="TFrame")
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.rowconfigure(0, weight=1)
        self.content.columnconfigure(0, weight=1)

        self._current_view = None
        self._navigate("pacientes")

    def _navigate(self, key):
        # Reset button colors
        for k, btn in self.nav_buttons.items():
            btn.configure(bg=BG_CARD, fg=TEXT_PRIMARY)
        self.nav_buttons[key].configure(bg=BG_INPUT, fg=ACCENT)

        # Destroy current view
        if self._current_view:
            self._current_view.destroy()

        c = self.ctrl
        if key == "pacientes":
            view = PacienteView(self.content, c.paciente_service)
        elif key == "medicos":
            view = MedicoView(self.content, c.medico_service)
        elif key == "citas":
            view = CitaView(self.content, c.cita_service, c.medico_service)
        elif key == "medicamentos":
            view = MedicamentoView(self.content, c.medicamento_service)
        elif key == "recetas":
            view = RecetaView(self.content, c.receta_service, c.medicamento_service)
        elif key == "reportes":
            view = ReporteView(self.content, c.reporte_service,
                               c.paciente_service, c.medico_service, c.medicamento_service)
        else:
            return

        view.grid(row=0, column=0, sticky="nsew")
        self._current_view = view
