from .base_repository import BaseRepository
from models.paciente import Paciente

class PacienteRepository(BaseRepository):
    def __init__(self, filepath="data/pacientes.json"):
        super().__init__(filepath, Paciente.from_dict)

    def find_by_cedula(self, cedula):
        for p in self._data:
            if p.cedula == cedula:
                return p
        return None

    def exists_cedula(self, cedula):
        return self.find_by_cedula(cedula) is not None

    def filter_by_padecimiento(self, padecimiento):
        return [p for p in self._data if p.padecimiento.lower() == padecimiento.lower()]

    def filter_by_provincia(self, provincia):
        return [p for p in self._data if p.provincia.lower() == provincia.lower()]
