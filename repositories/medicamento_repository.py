from .base_repository import BaseRepository
from models.medicamento import Medicamento

class MedicamentoRepository(BaseRepository):
    def __init__(self, filepath="data/medicamentos.json"):
        super().__init__(filepath, Medicamento.from_dict)

    def find_by_id(self, id_medicamento):
        for m in self._data:
            if m.id_medicamento == id_medicamento:
                return m
        return None

    def exists_id(self, id_medicamento):
        return self.find_by_id(id_medicamento) is not None

    def filter_by_categoria(self, categoria):
        return [m for m in self._data if m.categoria.lower() == categoria.lower()]
