from models.paciente import Paciente

PROVINCIAS = {"san josé", "alajuela", "cartago", "heredia", "guanacaste", "puntarenas", "limón"}

class PacienteService:
    def __init__(self, repo):
        self.repo = repo

    def registrar(self, cedula, nombre, telefono, correo, provincia, padecimiento):
        # Validaciones
        campos = [cedula, nombre, telefono, correo, provincia, padecimiento]
        if any(c.strip() == "" for c in campos):
            raise ValueError("Todos los campos son obligatorios.")
        if self.repo.exists_cedula(cedula.strip()):
            raise ValueError(f"Ya existe un paciente con cédula {cedula}.")
        if provincia.strip().lower() not in PROVINCIAS:
            raise ValueError(f"Provincia '{provincia}' no válida.")
        p = Paciente(cedula.strip(), nombre.strip(), telefono.strip(),
                     correo.strip(), provincia.strip(), padecimiento.strip())
        self.repo.add(p)
        return p

    def buscar_por_cedula(self, cedula):
        return self.repo.find_by_cedula(cedula.strip())

    def listar_todos(self):
        return self.repo.get_all()

    def listar_por_padecimiento(self, padecimiento):
        return self.repo.filter_by_padecimiento(padecimiento.strip())

    def listar_por_provincia(self, provincia):
        return self.repo.filter_by_provincia(provincia.strip())
