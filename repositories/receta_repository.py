from .base_repository import BaseRepository
from models.receta import Receta

class RecetaRepository(BaseRepository):
    def __init__(self, filepath="data/recetas.json"):
        super().__init__(filepath, Receta.from_dict)

    def filter_by_paciente(self, cedula_paciente):
        return [r for r in self._data if r.cedula_paciente == cedula_paciente]

    def filter_by_medico(self, cedula_medico):
        return [r for r in self._data if r.cedula_medico == cedula_medico]

    def filter_by_medicamento(self, id_medicamento):
        return [r for r in self._data if r.id_medicamento == id_medicamento]
