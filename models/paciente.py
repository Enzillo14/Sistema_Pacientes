class Paciente:
    def __init__(self, cedula, nombre, telefono, correo, provincia, padecimiento):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.provincia = provincia
        self.padecimiento = padecimiento

    def to_dict(self):
        return {
            "cedula": self.cedula,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "correo": self.correo,
            "provincia": self.provincia,
            "padecimiento": self.padecimiento
        }

    @staticmethod
    def from_dict(data):
        return Paciente(
            data["cedula"], data["nombre"], data["telefono"],
            data["correo"], data["provincia"], data["padecimiento"]
        )
