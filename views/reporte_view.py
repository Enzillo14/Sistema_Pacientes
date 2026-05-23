import tkinter as tk
from tkinter import ttk
from views.styles import *

class ReporteView(ttk.Frame):
    def __init__(self, parent, reporte_service, paciente_service, medico_service, medicamento_service):
        super().__init__(parent, style="TFrame")
        self.reporte_service = reporte_service
        self.paciente_service = paciente_service
        self.medico_service = medico_service
        self.medicamento_service = medicamento_service
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        ttk.Label(self, text="Reportes del Sistema", style="Title.TLabel").grid(
            row=0, column=0, sticky="w", padx=24, pady=(20, 0))

        btn_frame = ttk.Frame(self, style="TFrame")
        btn_frame.grid(row=1, column=0, sticky="ew", padx=24, pady=12)
        ttk.Button(btn_frame, text="Top 3 Pacientes con más Citas",
                   style="Accent.TButton", command=self._reporte_pacientes).pack(side="left", padx=(0, 8))
        ttk.Button(btn_frame, text="Top 3 Medicamentos más Recetados",
                   style="Accent.TButton", command=self._reporte_medicamentos).pack(side="left", padx=(0, 8))
        ttk.Button(btn_frame, text="Top 3 Médicos más Activos",
                   style="Accent.TButton", command=self._reporte_medicos).pack(side="left")

        self.lbl_titulo = ttk.Label(self, text="", style="Subtitle.TLabel",
                                    background=BG_DARK, foreground=ACCENT)
        self.lbl_titulo.grid(row=2, column=0, sticky="w", padx=24, pady=(4, 0))

        self.content_frame = ttk.Frame(self, style="TFrame")
        self.content_frame.grid(row=3, column=0, sticky="nsew", padx=16, pady=8)
        self.rowconfigure(3, weight=1)
        self.content_frame.columnconfigure(0, weight=1)

    def _clear(self):
        for w in self.content_frame.winfo_children():
            w.destroy()

    def _reporte_pacientes(self):
        self._clear()
        self.lbl_titulo.configure(text="📊 Top 3 — Pacientes con más Citas Registradas")
        data = self.reporte_service.top_pacientes_mas_citas()
        cols = ("pos", "cedula", "nombre", "citas")
        tbl_frame, tree = make_table(self.content_frame, cols)
        tbl_frame.pack(fill="both", expand=True, padx=8, pady=8)
        for col, hdr, w in zip(cols, ("#", "Cédula", "Nombre", "Citas"),
                               (40, 120, 220, 80)):
            tree.heading(col, text=hdr)
            tree.column(col, width=w)
        medals = ["🥇", "🥈", "🥉"]
        for i, (ced, nombre, total) in enumerate(data):
            tree.insert("", "end", values=(medals[i] if i < 3 else i+1, ced, nombre, total))
        if not data:
            ttk.Label(self.content_frame, text="No hay datos suficientes.",
                      style="Muted.TLabel").pack(pady=20)

    def _reporte_medicamentos(self):
        self._clear()
        self.lbl_titulo.configure(text="💊 Top 3 — Medicamentos más Recetados")
        data = self.reporte_service.top_medicamentos_mas_recetados()
        cols = ("pos", "id", "nombre", "cantidad")
        tbl_frame, tree = make_table(self.content_frame, cols)
        tbl_frame.pack(fill="both", expand=True, padx=8, pady=8)
        for col, hdr, w in zip(cols, ("#", "ID", "Nombre", "Total Recetado"),
                               (40, 100, 220, 120)):
            tree.heading(col, text=hdr)
            tree.column(col, width=w)
        medals = ["🥇", "🥈", "🥉"]
        for i, (id_med, nombre, total) in enumerate(data):
            tree.insert("", "end", values=(medals[i] if i < 3 else i+1, id_med, nombre, total))
        if not data:
            ttk.Label(self.content_frame, text="No hay datos suficientes.",
                      style="Muted.TLabel").pack(pady=20)

    def _reporte_medicos(self):
        self._clear()
        self.lbl_titulo.configure(text="👨‍⚕️ Top 3 — Médicos más Activos (Citas + Recetas)")
        data = self.reporte_service.top_medicos_mas_activos()
        cols = ("pos", "cedula", "nombre", "citas", "recetas", "total")
        tbl_frame, tree = make_table(self.content_frame, cols)
        tbl_frame.pack(fill="both", expand=True, padx=8, pady=8)
        for col, hdr, w in zip(cols,
                               ("#", "Cédula", "Nombre", "Citas", "Recetas", "Total"),
                               (40, 120, 200, 70, 80, 70)):
            tree.heading(col, text=hdr)
            tree.column(col, width=w)
        medals = ["🥇", "🥈", "🥉"]
        for i, (ced, nombre, citas, recetas, total) in enumerate(data):
            tree.insert("", "end", values=(
                medals[i] if i < 3 else i+1, ced, nombre, citas, recetas, total))
        if not data:
            ttk.Label(self.content_frame,
                      text="No hay médicos que califiquen (necesitan al menos 1 cita y 1 receta).",
                      style="Muted.TLabel").pack(pady=20)
