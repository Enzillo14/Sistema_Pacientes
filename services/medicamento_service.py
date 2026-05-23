from models.medicamento import Medicamento

class MedicamentoService:
    def __init__(self, repo):
        self.repo = repo

    def registrar(self, id_medicamento, nombre, cantidad_disponible, categoria):
        campos = [id_medicamento, nombre, str(cantidad_disponible), categoria]
        if any(str(c).strip() == "" for c in campos):
            raise ValueError("Todos los campos son obligatorios.")
        if self.repo.exists_id(id_medicamento.strip()):
            raise ValueError(f"Ya existe un medicamento con ID {id_medicamento}.")
        try:
            cantidad = int(cantidad_disponible)
        except ValueError:
            raise ValueError("La cantidad debe ser un número entero.")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0.")
        if categoria not in Medicamento.CATEGORIAS:
            raise ValueError(f"Categoría '{categoria}' no válida.")
        m = Medicamento(id_medicamento.strip(), nombre.strip(), cantidad, categoria)
        self.repo.add(m)
        return m

    def listar_todos(self):
        return self.repo.get_all()

    def listar_por_categoria(self, categoria):
        return self.repo.filter_by_categoria(categoria.strip())

    def buscar_por_id(self, id_medicamento):
        return self.repo.find_by_id(id_medicamento.strip())
