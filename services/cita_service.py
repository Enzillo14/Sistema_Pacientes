import calendar
from models.cita import Cita

class CitaService:
    def __init__(self, cita_repo, paciente_repo, medico_repo):
        self.cita_repo = cita_repo
        self.paciente_repo = paciente_repo
        self.medico_repo = medico_repo

    def _validar_fecha(self, dia, mes, anio):
        """Valida que la fecha exista y retorna string dd/mm/yyyy."""
        try:
            dia, mes, anio = int(dia), int(mes), int(anio)
        except ValueError:
            raise ValueError("Día, mes y año deben ser números.")
        if mes < 1 or mes > 12:
            raise ValueError("Mes inválido.")
        max_dias = calendar.monthrange(anio, mes)[1]
        if dia < 1 or dia > max_dias:
            raise ValueError(f"El mes {mes}/{anio} no tiene día {dia}.")
        return f"{dia:02d}/{mes:02d}/{anio:04d}"

    def registrar(self, cedula_paciente, cedula_medico, dia, mes, anio, motivo):
        campos = [cedula_paciente, cedula_medico, str(dia), str(mes), str(anio), motivo]
        if any(str(c).strip() == "" for c in campos):
            raise ValueError("Todos los campos son obligatorios.")

        paciente = self.paciente_repo.find_by_cedula(cedula_paciente.strip())
        if not paciente:
            raise ValueError(f"No existe paciente con cédula {cedula_paciente}.")

        medico = self.medico_repo.find_by_cedula(cedula_medico.strip())
        if not medico:
            raise ValueError(f"No existe médico con cédula {cedula_medico}.")

        if paciente.provincia.lower() != medico.provincia.lower():
            raise ValueError(
                f"El paciente ({paciente.provincia}) y el médico ({medico.provincia}) "
                "deben ser de la misma provincia."
            )

        fecha = self._validar_fecha(dia, mes, anio)

        if self.cita_repo.exists_cita(cedula_paciente.strip(), cedula_medico.strip(), fecha):
            raise ValueError("Ya existe una cita con esos datos en esa fecha.")

        c = Cita(cedula_paciente.strip(), cedula_medico.strip(), fecha, motivo.strip())
        self.cita_repo.add(c)
        return c

    def listar_por_medico(self, cedula_medico):
        return self.cita_repo.filter_by_medico(cedula_medico.strip())

    def listar_todas(self):
        return self.cita_repo.get_all()
