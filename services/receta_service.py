from models.receta import Receta

class RecetaService:
    def __init__(self, receta_repo, paciente_repo, medico_repo, medicamento_repo):
        self.receta_repo = receta_repo
        self.paciente_repo = paciente_repo
        self.medico_repo = medico_repo
        self.medicamento_repo = medicamento_repo

    def registrar(self, cedula_paciente, cedula_medico, id_medicamento, cantidad_recetada):
        campos = [cedula_paciente, cedula_medico, id_medicamento, str(cantidad_recetada)]
        if any(str(c).strip() == "" for c in campos):
            raise ValueError("Todos los campos son obligatorios.")

        if not self.paciente_repo.find_by_cedula(cedula_paciente.strip()):
            raise ValueError(f"No existe paciente con cédula {cedula_paciente}.")
        if not self.medico_repo.find_by_cedula(cedula_medico.strip()):
            raise ValueError(f"No existe médico con cédula {cedula_medico}.")
        if not self.medicamento_repo.find_by_id(id_medicamento.strip()):
            raise ValueError(f"No existe medicamento con ID {id_medicamento}.")

        try:
            cantidad = int(cantidad_recetada)
        except ValueError:
            raise ValueError("La cantidad recetada debe ser un número entero.")
        if cantidad <= 0:
            raise ValueError("La cantidad recetada debe ser mayor a 0.")

        r = Receta(cedula_paciente.strip(), cedula_medico.strip(), id_medicamento.strip(), cantidad)
        self.receta_repo.add(r)
        return r

    def listar_por_paciente(self, cedula_paciente):
        return self.receta_repo.filter_by_paciente(cedula_paciente.strip())

    def listar_por_medico(self, cedula_medico):
        return self.receta_repo.filter_by_medico(cedula_medico.strip())

    def listar_por_medicamento(self, id_medicamento):
        return self.receta_repo.filter_by_medicamento(id_medicamento.strip())

    def listar_todas(self):
        return self.receta_repo.get_all()
