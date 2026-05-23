import tkinter as tk
from tkinter import ttk
from views.styles import *

PROVINCIAS = ["San José", "Alajuela", "Cartago", "Heredia", "Guanacaste", "Puntarenas", "Limón"]

class PacienteView(ttk.Frame):
    def __init__(self, parent, service):
        super().__init__(parent, style="TFrame")
        self.service = service
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        ttk.Label(self, text="Gestión de Pacientes", style="Title.TLabel").grid(
            row=0, column=0, sticky="w", padx=24, pady=(20, 0))

        nb = ttk.Notebook(self)
        nb.grid(row=1, column=0, sticky="nsew", padx=16, pady=12)
        self.rowconfigure(1, weight=1)

        self.tab_reg = ttk.Frame(nb, style="TFrame")
        self.tab_buscar = ttk.Frame(nb, style="TFrame")
        self.tab_listar = ttk.Frame(nb, style="TFrame")
        nb.add(self.tab_reg, text="  Registrar  ")
        nb.add(self.tab_buscar, text="  Buscar  ")
        nb.add(self.tab_listar, text="  Listar  ")

        self._build_registro()
        self._build_buscar()
        self._build_listar()

    # ── REGISTRO ──────────────────────────────────────────────
    def _build_registro(self):
        card = make_card(self.tab_reg)
        card.pack(fill="x", padx=16, pady=16)
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Registrar Paciente", style="Subtitle.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        fields = [("Cédula *", "cedula"), ("Nombre *", "nombre"),
                  ("Teléfono *", "telefono"), ("Correo *", "correo"),
                  ("Padecimiento *", "padecimiento")]
        self._entries = {}
        for i, (lbl, key) in enumerate(fields, 1):
            ttk.Label(card, text=lbl, style="Muted.TLabel").grid(row=i, column=0, sticky="w", pady=4)
            e = ttk.Entry(card, width=35)
            e.grid(row=i, column=1, sticky="ew", padx=(10, 0), pady=4)
            self._entries[key] = e

        ttk.Label(card, text="Provincia *", style="Muted.TLabel").grid(
            row=6, column=0, sticky="w", pady=4)
        self._combo_prov = ttk.Combobox(card, values=PROVINCIAS, state="readonly", width=33)
        self._combo_prov.grid(row=6, column=1, sticky="ew", padx=(10, 0), pady=4)

        self.lbl_msg_reg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=400)
        self.lbl_msg_reg.grid(row=7, column=0, columnspan=2, pady=6)

        ttk.Button(card, text="Guardar Paciente", style="Accent.TButton",
                   command=self._registrar).grid(row=8, column=0, columnspan=2, sticky="ew", pady=4)

    def _registrar(self):
        try:
            self.service.registrar(
                self._entries["cedula"].get(), self._entries["nombre"].get(),
                self._entries["telefono"].get(), self._entries["correo"].get(),
                self._combo_prov.get(), self._entries["padecimiento"].get()
            )
            show_message(self.lbl_msg_reg, "Paciente registrado exitosamente.", "success")
            for e in self._entries.values():
                e.delete(0, "end")
            self._combo_prov.set("")
        except ValueError as ex:
            show_message(self.lbl_msg_reg, str(ex), "error")

    # ── BUSCAR ────────────────────────────────────────────────
    def _build_buscar(self):
        card = make_card(self.tab_buscar)
        card.pack(fill="x", padx=16, pady=16)
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Buscar por Cédula", style="Subtitle.TLabel").grid(
            row=0, column=0, columnspan=3, sticky="w", pady=(0, 10))
        ttk.Label(card, text="Cédula", style="Muted.TLabel").grid(row=1, column=0, sticky="w")
        self.entry_buscar = ttk.Entry(card, width=25)
        self.entry_buscar.grid(row=1, column=1, sticky="ew", padx=(8, 8))
        ttk.Button(card, text="Buscar", style="Accent.TButton",
                   command=self._buscar).grid(row=1, column=2)

        self.lbl_resultado = ttk.Label(card, text="", style="Card.TLabel", wraplength=500,
                                       justify="left")
        self.lbl_resultado.grid(row=2, column=0, columnspan=3, sticky="w", pady=(12, 0))

    def _buscar(self):
        p = self.service.buscar_por_cedula(self.entry_buscar.get())
        if p:
            txt = (f"Nombre: {p.nombre}\nCédula: {p.cedula}\nTeléfono: {p.telefono}\n"
                   f"Correo: {p.correo}\nProvincia: {p.provincia}\nPadecimiento: {p.padecimiento}")
            self.lbl_resultado.configure(text=txt, foreground=SUCCESS)
        else:
            self.lbl_resultado.configure(text="Paciente no encontrado.", foreground=ERROR)

    # ── LISTAR ────────────────────────────────────────────────
    def _build_listar(self):
        ctrl = make_card(self.tab_listar)
        ctrl.pack(fill="x", padx=16, pady=(16, 4))
        ctrl.columnconfigure(3, weight=1)

        ttk.Label(ctrl, text="Filtrar:", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        self.combo_filtro = ttk.Combobox(ctrl, values=["Todos", "Por Padecimiento", "Por Provincia"],
                                          state="readonly", width=20)
        self.combo_filtro.current(0)
        self.combo_filtro.grid(row=0, column=1, padx=8)
        self.combo_filtro.bind("<<ComboboxSelected>>", self._toggle_filtro)

        self.entry_filtro_val = ttk.Entry(ctrl, width=20)
        self.entry_filtro_val.grid(row=0, column=2, padx=(0, 8))

        self.combo_prov_filtro = ttk.Combobox(ctrl, values=PROVINCIAS, state="readonly", width=18)
        self.combo_prov_filtro.grid(row=0, column=2, padx=(0, 8))
        self.combo_prov_filtro.grid_remove()

        ttk.Button(ctrl, text="Aplicar", style="Accent.TButton",
                   command=self._listar).grid(row=0, column=3, sticky="e")

        tbl_frame, self.tree = make_table(self.tab_listar,
            ("cedula", "nombre", "telefono", "correo", "provincia", "padecimiento"))
        tbl_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for col, hdr in zip(("cedula", "nombre", "telefono", "correo", "provincia", "padecimiento"),
                             ("Cédula", "Nombre", "Teléfono", "Correo", "Provincia", "Padecimiento")):
            self.tree.heading(col, text=hdr)
            self.tree.column(col, width=110)
        self._listar()

    def _toggle_filtro(self, _=None):
        sel = self.combo_filtro.get()
        if sel == "Por Padecimiento":
            self.entry_filtro_val.grid()
            self.combo_prov_filtro.grid_remove()
        elif sel == "Por Provincia":
            self.entry_filtro_val.grid_remove()
            self.combo_prov_filtro.grid()
        else:
            self.entry_filtro_val.grid_remove()
            self.combo_prov_filtro.grid_remove()

    def _listar(self):
        self.tree.delete(*self.tree.get_children())
        sel = self.combo_filtro.get()
        if sel == "Por Padecimiento":
            data = self.service.listar_por_padecimiento(self.entry_filtro_val.get())
        elif sel == "Por Provincia":
            data = self.service.listar_por_provincia(self.combo_prov_filtro.get())
        else:
            data = self.service.listar_todos()
        for p in data:
            self.tree.insert("", "end", values=(
                p.cedula, p.nombre, p.telefono, p.correo, p.provincia, p.padecimiento))
