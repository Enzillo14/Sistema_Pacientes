from .base_repository import BaseRepository
from models.cita import Cita

class CitaRepository(BaseRepository):
    def __init__(self, filepath="data/citas.json"):
        super().__init__(filepath, Cita.from_dict)

    def exists_cita(self, cedula_paciente, cedula_medico, fecha):
        for c in self._data:
            if c.cedula_paciente == cedula_paciente and c.cedula_medico == cedula_medico and c.fecha == fecha:
                return True
        return False

    def filter_by_medico(self, cedula_medico):
        return [c for c in self._data if c.cedula_medico == cedula_medico]

    def filter_by_paciente(self, cedula_paciente):
        return [c for c in self._data if c.cedula_paciente == cedula_paciente]
