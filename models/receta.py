class Receta:
    def __init__(self, cedula_paciente, cedula_medico, id_medicamento, cantidad_recetada):
        self.cedula_paciente = cedula_paciente
        self.cedula_medico = cedula_medico
        self.id_medicamento = id_medicamento
        self.cantidad_recetada = cantidad_recetada

    def to_dict(self):
        return {
            "cedula_paciente": self.cedula_paciente,
            "cedula_medico": self.cedula_medico,
            "id_medicamento": self.id_medicamento,
            "cantidad_recetada": self.cantidad_recetada
        }

    @staticmethod
    def from_dict(data):
        return Receta(
            data["cedula_paciente"], data["cedula_medico"],
            data["id_medicamento"], data["cantidad_recetada"]
        )
