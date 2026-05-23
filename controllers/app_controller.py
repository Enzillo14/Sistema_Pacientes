import os
import sys

# Ensure data directory exists relative to where main.py is
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

from repositories import (
    PacienteRepository, MedicoRepository, CitaRepository,
    MedicamentoRepository, RecetaRepository, UsuarioRepository
)
from services import (
    PacienteService, MedicoService, CitaService,
    MedicamentoService, RecetaService, ReporteService, AuthService
)

class AppController:
    def __init__(self):
        # Repositories
        self.paciente_repo = PacienteRepository(os.path.join(DATA_DIR, "pacientes.json"))
        self.medico_repo = MedicoRepository(os.path.join(DATA_DIR, "medicos.json"))
        self.cita_repo = CitaRepository(os.path.join(DATA_DIR, "citas.json"))
        self.medicamento_repo = MedicamentoRepository(os.path.join(DATA_DIR, "medicamentos.json"))
        self.receta_repo = RecetaRepository(os.path.join(DATA_DIR, "recetas.json"))
        self.usuario_repo = UsuarioRepository(os.path.join(DATA_DIR, "usuarios.json"))

        # Services
        self.paciente_service = PacienteService(self.paciente_repo)
        self.medico_service = MedicoService(self.medico_repo)
        self.cita_service = CitaService(self.cita_repo, self.paciente_repo, self.medico_repo)
        self.medicamento_service = MedicamentoService(self.medicamento_repo)
        self.receta_service = RecetaService(
            self.receta_repo, self.paciente_repo, self.medico_repo, self.medicamento_repo
        )
        self.reporte_service = ReporteService(
            self.cita_repo, self.receta_repo,
            self.paciente_repo, self.medico_repo, self.medicamento_repo
        )
        self.auth_service = AuthService(self.usuario_repo)
