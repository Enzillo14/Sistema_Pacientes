from models.medico import Medico

PROVINCIAS = {"san josé", "alajuela", "cartago", "heredia", "guanacaste", "puntarenas", "limón"}

class MedicoService:
    def __init__(self, repo):
        self.repo = repo

    def registrar(self, cedula, nombre, telefono, correo, provincia, especialidad):
        campos = [cedula, nombre, telefono, correo, provincia, especialidad]
        if any(c.strip() == "" for c in campos):
            raise ValueError("Todos los campos son obligatorios.")
        if self.repo.exists_cedula(cedula.strip()):
            raise ValueError(f"Ya existe un médico con cédula {cedula}.")
        if provincia.strip().lower() not in PROVINCIAS:
            raise ValueError(f"Provincia '{provincia}' no válida.")
        m = Medico(cedula.strip(), nombre.strip(), telefono.strip(),
                   correo.strip(), provincia.strip(), especialidad.strip())
        self.repo.add(m)
        return m

    def buscar_por_cedula(self, cedula):
        return self.repo.find_by_cedula(cedula.strip())

    def listar_todos(self):
        return self.repo.get_all()

    def listar_por_especialidad(self, especialidad):
        return self.repo.filter_by_especialidad(especialidad.strip())

    def listar_por_provincia(self, provincia):
        return self.repo.filter_by_provincia(provincia.strip())
