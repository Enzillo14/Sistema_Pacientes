import tkinter as tk
from tkinter import ttk
from views.styles import *

class LoginView(tk.Toplevel):
    def __init__(self, parent, auth_service, on_success):
        super().__init__(parent)
        self.auth_service = auth_service
        self.on_success = on_success
        self.title("Sistema de Gestión de Pacientes — Iniciar Sesión")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.grab_set()
        self._build()
        self._center()

    def _center(self):
        self.update_idletasks()
        w, h = 420, 480
        x = (self.winfo_screenwidth() - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _build(self):
        outer = ttk.Frame(self, style="TFrame", padding=32)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="🏥", font=("Segoe UI", 40), style="TLabel").pack(pady=(10,0))
        ttk.Label(outer, text="Sistema de Gestión", style="Title.TLabel").pack()
        ttk.Label(outer, text="de Pacientes", style="Title.TLabel").pack()
        ttk.Label(outer, text="Inicie sesión para continuar", style="TLabel",
                  foreground=TEXT_SECONDARY).pack(pady=(4, 20))

        card = make_card(outer)
        card.pack(fill="x", pady=4)

        ttk.Label(card, text="Usuario", style="Muted.TLabel").pack(anchor="w")
        self.entry_user = ttk.Entry(card, width=32, font=FONT_BODY)
        self.entry_user.pack(fill="x", pady=(2, 10))

        ttk.Label(card, text="Contraseña", style="Muted.TLabel").pack(anchor="w")
        self.entry_pass = ttk.Entry(card, width=32, font=FONT_BODY, show="•")
        self.entry_pass.pack(fill="x", pady=(2, 10))

        self.lbl_msg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=340)
        self.lbl_msg.pack()

        btn_frame = ttk.Frame(card, style="Card.TFrame")
        btn_frame.pack(fill="x", pady=(10, 0))
        ttk.Button(btn_frame, text="Iniciar Sesión", style="Accent.TButton",
                   command=self._login).pack(fill="x", pady=(0, 6))
        ttk.Button(btn_frame, text="Registrar nuevo usuario",
                   command=self._show_register).pack(fill="x")

        self.entry_user.focus()
        self.entry_pass.bind("<Return>", lambda e: self._login())

    def _login(self):
        try:
            self.auth_service.login(self.entry_user.get(), self.entry_pass.get())
            self.destroy()
            self.on_success()
        except ValueError as e:
            show_message(self.lbl_msg, str(e), "error")

    def _show_register(self):
        RegisterView(self, self.auth_service)


class RegisterView(tk.Toplevel):
    def __init__(self, parent, auth_service):
        super().__init__(parent)
        self.auth_service = auth_service
        self.title("Registrar Usuario")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.grab_set()
        self._build()
        self._center()

    def _center(self):
        self.update_idletasks()
        w, h = 380, 320
        x = (self.winfo_screenwidth() - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _build(self):
        outer = ttk.Frame(self, style="TFrame", padding=24)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="Nuevo Usuario", style="Title.TLabel").pack(pady=(0, 16))
        card = make_card(outer)
        card.pack(fill="x")

        ttk.Label(card, text="Usuario", style="Muted.TLabel").pack(anchor="w")
        self.entry_user = ttk.Entry(card, width=30, font=FONT_BODY)
        self.entry_user.pack(fill="x", pady=(2, 10))

        ttk.Label(card, text="Contraseña", style="Muted.TLabel").pack(anchor="w")
        self.entry_pass = ttk.Entry(card, width=30, font=FONT_BODY, show="•")
        self.entry_pass.pack(fill="x", pady=(2, 10))

        self.lbl_msg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=320)
        self.lbl_msg.pack()

        ttk.Button(card, text="Registrar", style="Accent.TButton",
                   command=self._registrar).pack(fill="x", pady=(10, 0))

    def _registrar(self):
        try:
            self.auth_service.registrar_usuario(self.entry_user.get(), self.entry_pass.get())
            show_message(self.lbl_msg, "Usuario registrado exitosamente.", "success")
            self.after(1500, self.destroy)
        except ValueError as e:
            show_message(self.lbl_msg, str(e), "error")
