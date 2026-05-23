class Cita:
    def __init__(self, cedula_paciente, cedula_medico, fecha, motivo):
        self.cedula_paciente = cedula_paciente
        self.cedula_medico = cedula_medico
        self.fecha = fecha  # string "dd/mm/yyyy"
        self.motivo = motivo

    def to_dict(self):
        return {
            "cedula_paciente": self.cedula_paciente,
            "cedula_medico": self.cedula_medico,
            "fecha": self.fecha,
            "motivo": self.motivo
        }

    @staticmethod
    def from_dict(data):
        return Cita(
            data["cedula_paciente"], data["cedula_medico"],
            data["fecha"], data["motivo"]
        )
