from PacienteGeneral import PacienteGeneral
from pacienteUrgeuncias import PacienteUrgencias
from pacienteUCI import PacienteUCI
from SistemaClinica import SistemaClinica

# Crear sistema
clinica = SistemaClinica()

# Agregar pacientes
p1 = PacienteGeneral("Ana Perez", "1001", 150000.40,5, "Medicina General", 0.20)
p2 = PacienteUrgencias("Luis Gómez", "1002", 160000,8, 3)
p3 = PacienteUCI("Marta Díaz", "1003", 250000, 3, True)
p4 = PacienteUCI("Carlos Ruiz", "1004", 200000, 4, False)

clinica.agregar_paciente(p1)
clinica.agregar_paciente(p2)
clinica.agregar_paciente(p3)
clinica.agregar_paciente(p4)

# Mostrar reporte
clinica.generar_reporte_costos()
