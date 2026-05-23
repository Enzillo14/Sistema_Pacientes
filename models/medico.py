class Medico:
    def __init__(self, cedula, nombre, telefono, correo, provincia, especialidad):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.provincia = provincia
        self.especialidad = especialidad

    def to_dict(self):
        return {
            "cedula": self.cedula,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "correo": self.correo,
            "provincia": self.provincia,
            "especialidad": self.especialidad
        }

    @staticmethod
    def from_dict(data):
        return Medico(
            data["cedula"], data["nombre"], data["telefono"],
            data["correo"], data["provincia"], data["especialidad"]
        )
