import tkinter as tk
from tkinter import ttk
from views.styles import *
from models.medicamento import Medicamento

class MedicamentoView(ttk.Frame):
    def __init__(self, parent, service):
        super().__init__(parent, style="TFrame")
        self.service = service
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        ttk.Label(self, text="Gestión de Medicamentos", style="Title.TLabel").grid(
            row=0, column=0, sticky="w", padx=24, pady=(20, 0))
        nb = ttk.Notebook(self)
        nb.grid(row=1, column=0, sticky="nsew", padx=16, pady=12)
        self.rowconfigure(1, weight=1)

        self.tab_reg = ttk.Frame(nb, style="TFrame")
        self.tab_listar = ttk.Frame(nb, style="TFrame")
        nb.add(self.tab_reg, text="  Registrar  ")
        nb.add(self.tab_listar, text="  Listar  ")

        self._build_registro()
        self._build_listar()

    def _build_registro(self):
        card = make_card(self.tab_reg)
        card.pack(fill="x", padx=16, pady=16)
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Registrar Medicamento", style="Subtitle.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        fields = [("ID Medicamento *", "id"), ("Nombre *", "nombre"),
                  ("Cantidad Disponible *", "cantidad")]
        self._entries = {}
        for i, (lbl, key) in enumerate(fields, 1):
            ttk.Label(card, text=lbl, style="Muted.TLabel").grid(row=i, column=0, sticky="w", pady=4)
            e = ttk.Entry(card, width=35)
            e.grid(row=i, column=1, sticky="ew", padx=(10, 0), pady=4)
            self._entries[key] = e

        ttk.Label(card, text="Categoría *", style="Muted.TLabel").grid(row=4, column=0, sticky="w", pady=4)
        self.combo_cat = ttk.Combobox(card, values=Medicamento.CATEGORIAS, state="readonly", width=33)
        self.combo_cat.grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=4)

        self.lbl_msg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=400)
        self.lbl_msg.grid(row=5, column=0, columnspan=2, pady=6)
        ttk.Button(card, text="Guardar Medicamento", style="Accent.TButton",
                   command=self._registrar).grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)

    def _registrar(self):
        try:
            self.service.registrar(
                self._entries["id"].get(), self._entries["nombre"].get(),
                self._entries["cantidad"].get(), self.combo_cat.get()
            )
            show_message(self.lbl_msg, "Medicamento registrado exitosamente.", "success")
            for e in self._entries.values():
                e.delete(0, "end")
            self.combo_cat.set("")
        except ValueError as ex:
            show_message(self.lbl_msg, str(ex), "error")

    def _build_listar(self):
        ctrl = make_card(self.tab_listar)
        ctrl.pack(fill="x", padx=16, pady=(16, 4))
        ctrl.columnconfigure(3, weight=1)

        ttk.Label(ctrl, text="Filtrar:", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        self.combo_filtro = ttk.Combobox(ctrl, values=["Todos", "Por Categoría"],
                                          state="readonly", width=18)
        self.combo_filtro.current(0)
        self.combo_filtro.grid(row=0, column=1, padx=8)
        self.combo_filtro.bind("<<ComboboxSelected>>", self._toggle_filtro)

        self.combo_cat_filtro = ttk.Combobox(ctrl, values=Medicamento.CATEGORIAS,
                                              state="readonly", width=22)
        self.combo_cat_filtro.grid(row=0, column=2, padx=(0, 8))
        self.combo_cat_filtro.grid_remove()

        ttk.Button(ctrl, text="Aplicar", style="Accent.TButton",
                   command=self._listar).grid(row=0, column=3, sticky="e")

        cols = ("id", "nombre", "cantidad", "categoria")
        tbl_frame, self.tree = make_table(self.tab_listar, cols)
        tbl_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for col, hdr, w in zip(cols, ("ID", "Nombre", "Cantidad Disponible", "Categoría"),
                               (100, 180, 140, 200)):
            self.tree.heading(col, text=hdr)
            self.tree.column(col, width=w)
        self._listar()

    def _toggle_filtro(self, _=None):
        if self.combo_filtro.get() == "Por Categoría":
            self.combo_cat_filtro.grid()
        else:
            self.combo_cat_filtro.grid_remove()

    def _listar(self):
        self.tree.delete(*self.tree.get_children())
        if self.combo_filtro.get() == "Por Categoría":
            data = self.service.listar_por_categoria(self.combo_cat_filtro.get())
        else:
            data = self.service.listar_todos()
        for m in data:
            self.tree.insert("", "end", values=(
                m.id_medicamento, m.nombre, m.cantidad_disponible, m.categoria))
