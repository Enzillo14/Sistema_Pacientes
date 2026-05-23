# Sistema de Gestión de Pacientes

Sistema de software de interés social desarrollado para la gestión de pacientes, médicos, citas médicas, medicamentos y recetas. Proyecto para el curso Desarrollo de Software III — UCR Sede del Pacífico.

## Descripción

Aplicación de escritorio desarrollada en Python con Tkinter que permite gestionar de forma integral los procesos de una clínica o centro de salud comunitario, incluyendo autenticación de usuarios, registro de entidades, reportes estadísticos y persistencia de datos en JSON.

## Arquitectura

El sistema sigue la arquitectura **MVC extendida** con las siguientes capas:

```
sistema_pacientes/
├── main.py                      # Punto de entrada
├── models/                      # Capa de Modelo (entidades de datos)
│   ├── paciente.py
│   ├── medico.py
│   ├── cita.py
│   ├── medicamento.py
│   ├── receta.py
│   └── usuario.py
├── repositories/                # Capa de Repositorio (persistencia JSON)
│   ├── base_repository.py
│   ├── paciente_repository.py
│   ├── medico_repository.py
│   ├── cita_repository.py
│   ├── medicamento_repository.py
│   ├── receta_repository.py
│   └── usuario_repository.py
├── services/                    # Capa de Servicio (lógica de negocio)
│   ├── paciente_service.py
│   ├── medico_service.py
│   ├── cita_service.py
│   ├── medicamento_service.py
│   ├── receta_service.py
│   ├── reporte_service.py
│   └── auth_service.py
├── controllers/                 # Capa de Controlador (coordinación)
│   └── app_controller.py
├── views/                       # Capa de Vista (GUI modular)
│   ├── styles.py
│   ├── login_view.py
│   ├── main_window.py
│   ├── paciente_view.py
│   ├── medico_view.py
│   ├── cita_view.py
│   ├── medicamento_view.py
│   ├── receta_view.py
│   └── reporte_view.py
└── data/                        # Archivos JSON de persistencia
    ├── usuarios.json
    ├── pacientes.json
    ├── medicos.json
    ├── citas.json
    ├── medicamentos.json
    └── recetas.json
```

## Principios SOLID aplicados

- **S — Single Responsibility**: Cada clase tiene una única responsabilidad. Los modelos solo representan datos, los repositorios solo gestionan persistencia, los servicios solo contienen lógica de negocio, y las vistas solo manejan la interfaz.
- **O — Open/Closed**: `BaseRepository` puede extenderse sin modificarse. Cada repositorio específico hereda y agrega comportamiento sin alterar la clase base.
- **L — Liskov Substitution**: Los repositorios específicos sustituyen correctamente a `BaseRepository` sin romper el contrato.
- **I — Interface Segregation**: Cada servicio expone solo los métodos relevantes para su entidad. No se fuerza a ningún cliente a depender de métodos que no usa.
- **D — Dependency Inversion**: Los servicios reciben los repositorios por inyección de dependencias a través del `AppController`, no los instancian directamente.

## Estructuras de datos utilizadas

- **Listas**: almacenamiento interno en repositorios (`self._data = []`), resultados de filtros.
- **Diccionarios**: serialización/deserialización JSON (`to_dict` / `from_dict`), conteo en reportes.
- **Tuplas**: resultados de reportes retornados como tuplas `(cedula, nombre, total)`.
- **Conjuntos (sets)**: en `ReporteService` para calcular la intersección de médicos con citas y recetas (`medicos_con_citas & medicos_con_recetas`).

## Instrucciones de uso

### Requisitos

- Python 3.8 o superior
- Tkinter (incluido en la instalación estándar de Python)

### Ejecutar la aplicación

```bash
cd sistema_pacientes
python main.py
```

### Credenciales por defecto

- **Usuario**: `admin`
- **Contraseña**: `admin123`

Se pueden registrar nuevos usuarios desde la pantalla de login.

### Módulos disponibles

1. **Pacientes**: Registrar, buscar por cédula, listar por padecimiento, por provincia o todos.
2. **Médicos**: Registrar, buscar por cédula, listar por especialidad, por provincia o todos.
3. **Citas Médicas**: Registrar con validación de fecha y provincia, listar por médico o todas.
4. **Medicamentos**: Registrar con categoría predefinida, listar por categoría o todos.
5. **Recetas**: Registrar seleccionando medicamento desde combobox, listar por paciente/médico/medicamento.
6. **Reportes**: Top 3 pacientes con más citas, Top 3 medicamentos más recetados, Top 3 médicos más activos.

### Validaciones implementadas

- Campos obligatorios no vacíos en todos los módulos.
- Cédulas únicas (no repetidas) para pacientes y médicos.
- Provincia válida (7 provincias de Costa Rica).
- Fecha válida (día/mes/año real, e.g. no acepta 30 de febrero).
- Paciente y médico deben ser de la misma provincia para registrar una cita.
- Cantidad mayor a 0 en medicamentos y recetas.
- Cita no duplicada (mismo paciente, médico y fecha).
