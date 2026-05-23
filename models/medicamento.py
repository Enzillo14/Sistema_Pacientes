class Medicamento:
    CATEGORIAS = [
        "Analgésico", "Antibiótico", "Antiinflamatorio", "Antihipertensivo",
        "Antidiabético", "Antihistamínico", "Antiácido",
        "Vitaminas y Suplementos", "Antiparasitario"
    ]

    def __init__(self, id_medicamento, nombre, cantidad_disponible, categoria):
        self.id_medicamento = id_medicamento
        self.nombre = nombre
        self.cantidad_disponible = cantidad_disponible
        self.categoria = categoria

    def to_dict(self):
        return {
            "id_medicamento": self.id_medicamento,
            "nombre": self.nombre,
            "cantidad_disponible": self.cantidad_disponible,
            "categoria": self.categoria
        }

    @staticmethod
    def from_dict(data):
        return Medicamento(
            data["id_medicamento"], data["nombre"],
            data["cantidad_disponible"], data["categoria"]
        )
