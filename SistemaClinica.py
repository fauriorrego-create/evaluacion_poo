class SistemaClinica:
    def __init__(self):
        self.pacientes = []

    def agregar_paciente(self, paciente):
        if hasattr(paciente, "valido") and paciente.valido:
            self.pacientes.append(paciente)
        else:
            print(f"No se agregó un paciente inválido al sistema.\n")

    def generar_reporte_costos(self):
        print("=== REPORTE DE FACTURACIÓN CLÍNICA ===")

        total_facturacion = 0
        total_tasa_adm = 0
        contador_validos = 0

        for i, p in enumerate(self.pacientes, 1):
            if not getattr(p, "valido", False):
                continue

            info = p.mostrar_info()
            if info:
                print("-------------------------------------------")
                print(f"{i}. {info}")
                costo_final = p.calcular_costo_final()
                total_facturacion += costo_final
                total_tasa_adm += costo_final * p.TASA_ADM_CLINICA / (1 + p.TASA_ADM_CLINICA)
                contador_validos += 1

        if contador_validos > 0:
            print("-------------------------------------------")
            print(f"TOTAL FACTURACIÓN CLÍNICA: ${total_facturacion:,.0f}")
            print(f"TOTAL INGRESOS por Tasa Administrativa (5%): ${total_tasa_adm:,.0f}")
        else:
            print("⚠️ No hay pacientes válidos para mostrar en el reporte.")
