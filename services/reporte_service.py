class ReporteService:
    def __init__(self, cita_repo, receta_repo, paciente_repo, medico_repo, medicamento_repo):
        self.cita_repo = cita_repo
        self.receta_repo = receta_repo
        self.paciente_repo = paciente_repo
        self.medico_repo = medico_repo
        self.medicamento_repo = medicamento_repo

    def top_pacientes_mas_citas(self, top=3):
        """Pacientes con más citas registradas (Top 3)."""
        conteo = {}  # dict: cedula -> count
        for cita in self.cita_repo.get_all():
            conteo[cita.cedula_paciente] = conteo.get(cita.cedula_paciente, 0) + 1

        # Ordenar usando lista de tuplas
        ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:top]

        resultado = []
        for cedula, total in ranking:
            p = self.paciente_repo.find_by_cedula(cedula)
            nombre = p.nombre if p else "Desconocido"
            resultado.append((cedula, nombre, total))
        return resultado

    def top_medicamentos_mas_recetados(self, top=3):
        """Medicamentos que más se recetan (Top 3)."""
        conteo = {}  # dict: id_med -> cantidad total recetada
        for receta in self.receta_repo.get_all():
            conteo[receta.id_medicamento] = conteo.get(receta.id_medicamento, 0) + receta.cantidad_recetada

        ranking = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:top]

        resultado = []
        for id_med, total in ranking:
            med = self.medicamento_repo.find_by_id(id_med)
            nombre = med.nombre if med else "Desconocido"
            resultado.append((id_med, nombre, total))
        return resultado

    def top_medicos_mas_activos(self, top=3):
        """Médicos más activos (citas + recetas), debe tener al menos 1 cita y 1 receta."""
        # Usar conjuntos para saber quiénes califican
        medicos_con_citas = set(c.cedula_medico for c in self.cita_repo.get_all())
        medicos_con_recetas = set(r.cedula_medico for r in self.receta_repo.get_all())
        medicos_calificados = medicos_con_citas & medicos_con_recetas  # intersección

        conteo_citas = {}
        for c in self.cita_repo.get_all():
            conteo_citas[c.cedula_medico] = conteo_citas.get(c.cedula_medico, 0) + 1

        conteo_recetas = {}
        for r in self.receta_repo.get_all():
            conteo_recetas[r.cedula_medico] = conteo_recetas.get(r.cedula_medico, 0) + 1

        puntajes = {}
        for cedula in medicos_calificados:
            puntajes[cedula] = conteo_citas.get(cedula, 0) + conteo_recetas.get(cedula, 0)

        ranking = sorted(puntajes.items(), key=lambda x: x[1], reverse=True)[:top]

        resultado = []
        for cedula, total in ranking:
            m = self.medico_repo.find_by_cedula(cedula)
            nombre = m.nombre if m else "Desconocido"
            citas = conteo_citas.get(cedula, 0)
            recetas = conteo_recetas.get(cedula, 0)
            resultado.append((cedula, nombre, citas, recetas, total))
        return resultado
