import tkinter as tk
from tkinter import ttk
from views.styles import *

class CitaView(ttk.Frame):
    def __init__(self, parent, service, medico_service):
        super().__init__(parent, style="TFrame")
        self.service = service
        self.medico_service = medico_service
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        ttk.Label(self, text="Gestión de Citas Médicas", style="Title.TLabel").grid(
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
        ttk.Label(card, text="Registrar Cita", style="Subtitle.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        ttk.Label(card, text="Cédula Paciente *", style="Muted.TLabel").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_pac = ttk.Entry(card, width=35)
        self.entry_pac.grid(row=1, column=1, sticky="ew", padx=(10,0), pady=4)

        ttk.Label(card, text="Cédula Médico *", style="Muted.TLabel").grid(row=2, column=0, sticky="w", pady=4)
        self.entry_med = ttk.Entry(card, width=35)
        self.entry_med.grid(row=2, column=1, sticky="ew", padx=(10,0), pady=4)

        # Fecha: dia / mes / año
        ttk.Label(card, text="Fecha *", style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=4)
        fecha_frame = ttk.Frame(card, style="Card.TFrame")
        fecha_frame.grid(row=3, column=1, sticky="w", padx=(10,0), pady=4)
        self.entry_dia = ttk.Entry(fecha_frame, width=4)
        self.entry_dia.pack(side="left")
        ttk.Label(fecha_frame, text="/", style="Muted.TLabel").pack(side="left")
        self.entry_mes = ttk.Entry(fecha_frame, width=4)
        self.entry_mes.pack(side="left")
        ttk.Label(fecha_frame, text="/", style="Muted.TLabel").pack(side="left")
        self.entry_anio = ttk.Entry(fecha_frame, width=6)
        self.entry_anio.pack(side="left")
        ttk.Label(fecha_frame, text="  (dd/mm/aaaa)", style="Muted.TLabel").pack(side="left")

        ttk.Label(card, text="Motivo *", style="Muted.TLabel").grid(row=4, column=0, sticky="w", pady=4)
        self.entry_motivo = ttk.Entry(card, width=35)
        self.entry_motivo.grid(row=4, column=1, sticky="ew", padx=(10,0), pady=4)

        self.lbl_msg = ttk.Label(card, text="", style="Muted.TLabel", wraplength=400)
        self.lbl_msg.grid(row=5, column=0, columnspan=2, pady=6)
        ttk.Button(card, text="Guardar Cita", style="Accent.TButton",
                   command=self._registrar).grid(row=6, column=0, columnspan=2, sticky="ew", pady=4)

    def _registrar(self):
        try:
            self.service.registrar(
                self.entry_pac.get(), self.entry_med.get(),
                self.entry_dia.get(), self.entry_mes.get(), self.entry_anio.get(),
                self.entry_motivo.get()
            )
            show_message(self.lbl_msg, "Cita registrada exitosamente.", "success")
            for e in [self.entry_pac, self.entry_med, self.entry_dia,
                      self.entry_mes, self.entry_anio, self.entry_motivo]:
                e.delete(0, "end")
        except ValueError as ex:
            show_message(self.lbl_msg, str(ex), "error")

    def _build_listar(self):
        ctrl = make_card(self.tab_listar)
        ctrl.pack(fill="x", padx=16, pady=(16, 4))
        ctrl.columnconfigure(3, weight=1)

        ttk.Label(ctrl, text="Filtrar:", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        self.combo_filtro = ttk.Combobox(ctrl, values=["Todas", "Por Médico"],
                                          state="readonly", width=18)
        self.combo_filtro.current(0)
        self.combo_filtro.grid(row=0, column=1, padx=8)
        self.combo_filtro.bind("<<ComboboxSelected>>", self._toggle_filtro)

        self.entry_filtro_val = ttk.Entry(ctrl, width=20)
        self.entry_filtro_val.grid(row=0, column=2, padx=(0, 8))
        self.entry_filtro_val.grid_remove()

        ttk.Button(ctrl, text="Aplicar", style="Accent.TButton",
                   command=self._listar).grid(row=0, column=3, sticky="e")

        cols = ("paciente", "medico", "fecha", "motivo")
        tbl_frame, self.tree = make_table(self.tab_listar, cols)
        tbl_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        for col, hdr, w in zip(cols, ("Cédula Paciente", "Cédula Médico", "Fecha", "Motivo"),
                               (130, 130, 100, 250)):
            self.tree.heading(col, text=hdr)
            self.tree.column(col, width=w)
        self._listar()

    def _toggle_filtro(self, _=None):
        if self.combo_filtro.get() == "Por Médico":
            self.entry_filtro_val.grid()
        else:
            self.entry_filtro_val.grid_remove()

    def _listar(self):
        self.tree.delete(*self.tree.get_children())
        if self.combo_filtro.get() == "Por Médico":
            data = self.service.listar_por_medico(self.entry_filtro_val.get())
        else:
            data = self.service.listar_todas()
        for c in data:
            self.tree.insert("", "end", values=(c.cedula_paciente, c.cedula_medico, c.fecha, c.motivo))
