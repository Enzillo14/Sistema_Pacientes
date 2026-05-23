import tkinter as tk
from tkinter import ttk
from views.styles import *

class RecetaView(ttk.Frame):
    def __init__(self, parent, service, medicamento_service):
        super().__init__(parent, style="TFrame")
        self.service = service
        self.medicamento_service = medicamento_service
        self._build()

    def _get_medicamentos_opciones(self):
        meds = self.medicamento_service.listar_todos()
        return [f"{m.id_medicamento} – {m.nombre} – Disp: {m.cantidad_disponible}" for m in meds]

    def _build(self):
        self.columnconfigure(0, weight=1)
        ttk.Label(self, text="Gestión de Recetas", style="Title.TLabel").grid(
            row=0, column=0, sticky="w", padx=24, pady=(20, 0))
        nb = ttk.Notebook(self)
        nb.grid(row=1, column=0, sticky="nsew", padx=16, pady=12)
        self.rowconfigure(1, weight=1)

        self.tab_reg = ttk.Frame(nb, style="TFrame")
        self.tab_listar = ttk.Frame(nb, style="TFrame")
        nb.add(self.tab_reg, text="  Registrar  ")
        nb.add(self.tab_listar, text="  Listar  ")
        nb.bind("<<NotebookTabChanged>>", self._on_tab_change)

        self._build_registro()
        self._build_listar()

    def _on_tab_change(self, _=None):
        # Refresh medicamento combobox when switching tabs
        opciones = self._get_medicamentos_opciones()
        self.combo_med["values"] = opciones

    def _build_registro(self):
        card = make_card(self.tab_reg)
        card.pack(fill="x", padx=16, pady=16)
        card.columnconfigure(1, weight=1)
        ttk.Label(card, text="Registrar Receta", style="Subtitle.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        ttk.Label(card, text="Cédula Paciente *", style="Muted.TLabel").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_pac = ttk.Entry(card, width=35)
        self.entry_pac.grid(row=1, column=1, sticky="ew", padx=(10,0), pady=4)

        ttk.Label(card, text="Cédula Médico *", style="Muted.TLabel").grid(row=2, column=0, sticky="w", pady=4)
        self.entry_med = ttk.Entry(card, width=35)
        self.entry_med.grid(row=2, column=1, sticky="ew", padx=(10,0), pady=4)

        ttk.Label(card, text="Medicamento *", style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=4)
        self.combo_med = ttk.Combobox(card, values=self._get_medicamentos_opciones(),
                                      state="readonly", width=45)
        self.combo_med.grid(row=3, column=1, sticky="ew", padx=(10,0), pady=4)

        ttk.Label(card, text="Cantidad Recetada *", style="Muted.TLabel").grid(row=4, column=0, sticky="w", pady=4)
        self.entry_cant = ttk.Entry(card, width=10)
        self.entry_cant.grid(row=4, column=1, sticky="w", padx=(10,0), pady=4)

        self.lbl_msg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=400)
        self.lbl_msg.grid(row=5, column=0, columnspan=2, pady=6)
        ttk.Button(card, text="Guardar Receta", style="Accent.TButton",
                   command=self._registrar).grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)

    def _registrar(self):
        try:
            med_sel = self.combo_med.get()
            if not med_sel:
                raise ValueError("Debe seleccionar un medicamento.")
            id_med = med_sel.split(" – ")[0].strip()
            self.service.registrar(
                self.entry_pac.get(), self.entry_med.get(),
                id_med, self.entry_cant.get()
            )
            show_message(self.lbl_msg, "Receta registrada exitosamente.", "success")
            self.entry_pac.delete(0, "end")
            self.entry_med.delete(0, "end")
            self.combo_med.set("")
            self.entry_cant.delete(0, "end")
        except ValueError as ex:
            show_message(self.lbl_msg, str(ex), "error")

    def _build_listar(self):
        ctrl = make_card(self.tab_listar)
        ctrl.pack(fill="x", padx=16, pady=(16, 4))
        ctrl.columnconfigure(3, weight=1)

        ttk.Label(ctrl, text="Filtrar:", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        self.combo_filtro = ttk.Combobox(ctrl,
            values=["Todas", "Por Paciente", "Por Médico", "Por Medicamento"],
            state="readonly", width=18)
        self.combo_filtro.current(0)
        self.combo_filtro.grid(row=0, column=1, padx=8)
        self.combo_filtro.bind("<<ComboboxSelected>>", self._toggle_filtro)

        self.entry_filtro_val = ttk.Entry(ctrl, width=20)
        self.entry_filtro_val.grid(row=0, column=2, padx=(0, 8))
        self.entry_filtro_val.grid_remove()

        ttk.Button(ctrl, text="Aplicar", style="Accent.TButton",
                   command=self._listar).grid(row=0, column=3, sticky="e")

        cols = ("paciente", "medico", "medicamento", "cantidad")
        tbl_frame, self.tree = make_table(self.tab_listar, cols)
        tbl_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for col, hdr, w in zip(cols, ("Cédula Paciente", "Cédula Médico", "ID Medicamento", "Cantidad"),
                               (130, 130, 130, 100)):
            self.tree.heading(col, text=hdr)
            self.tree.column(col, width=w)
        self._listar()

    def _toggle_filtro(self, _=None):
        sel = self.combo_filtro.get()
        if sel != "Todas":
            self.entry_filtro_val.grid()
            if sel == "Por Paciente":
                self.entry_filtro_val.configure(width=20)
        else:
            self.entry_filtro_val.grid_remove()

    def _listar(self):
        self.tree.delete(*self.tree.get_children())
        sel = self.combo_filtro.get()
        val = self.entry_filtro_val.get()
        if sel == "Por Paciente":
            data = self.service.listar_por_paciente(val)
        elif sel == "Por Médico":
            data = self.service.listar_por_medico(val)
        elif sel == "Por Medicamento":
            data = self.service.listar_por_medicamento(val)
        else:
            data = self.service.listar_todas()
        for r in data:
            self.tree.insert("", "end", values=(
                r.cedula_paciente, r.cedula_medico, r.id_medicamento, r.cantidad_recetada))
