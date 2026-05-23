from .base_repository import BaseRepository
from models.medico import Medico

class MedicoRepository(BaseRepository):
    def __init__(self, filepath="data/medicos.json"):
        super().__init__(filepath, Medico.from_dict)

    def find_by_cedula(self, cedula):
        for m in self._data:
            if m.cedula == cedula:
                return m
        return None

    def exists_cedula(self, cedula):
        return self.find_by_cedula(cedula) is not None

    def filter_by_especialidad(self, especialidad):
        return [m for m in self._data if m.especialidad.lower() == especialidad.lower()]

    def filter_by_provincia(self, provincia):
        return [m for m in self._data if m.provincia.lower() == provincia.lower()]
