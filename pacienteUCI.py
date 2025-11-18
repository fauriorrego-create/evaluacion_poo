from paciente import Paciente

class PacienteUCI(Paciente):
    COSTO_DIA_UCI = 800000  #costo fijo de un dia en la uci

    def __init__(self, nombre, identificacion, costo_base, dias_hospitalizacion, soporte_vital):
        # Llamar al constructor de la clase base
        super().__init__(nombre, identificacion, costo_base, dias_hospitalizacion)

        self.valido = self.valido
        #bloque de asignaciones, validaciones y manejo de errores
        try:
            #validaciones
            if not isinstance(soporte_vital, bool):
                raise TypeError("El parámetro 'soporte_vital' debe ser True o False.")

            #asignaciones
            
            self._soporte_vital = soporte_vital
        #manejo de errores
        except (TypeError, ValueError) as e:
            print(f"Error al crear paciente UCI: {e}")
            self.valido = False  # Marcar paciente como inválido

    #metodo para calcular costo con validaciones y manejo de errores
    def calcular_costo(self):
        if not self.valido:
            return 0.0
        try:
            costo = self._costo_base + (self._dias_hospitalizacion * self.COSTO_DIA_UCI)

            # Si tiene soporte vital, se cobra un 25% adicional
            if self._soporte_vital:
                costo *= 1.25  

            if costo < 0:
                raise ValueError("El costo calculado no puede ser negativo.")
            return costo
        except Exception as e:
            print(f"Error al calcular costo del paciente UCI: {e}")
            self.valido = False
            return 0.0

    #mostrar datos del paciente UCI
    def mostrar_info(self):
        if not self.valido:
            return ""
        try:
            soporte = "Con Soporte Vital" if self._soporte_vital else "Sin Soporte"
            costo_final = self.calcular_costo_final()
            return (f"Paciente: {self._nombre}\n (UCI - {self._dias_hospitalizacion} días, {soporte}) "
                    f"\n-> Costo Final: ${costo_final:,.0f}")
        except Exception as e:
            print(f"Error al mostrar información del paciente UCI: {e}")
            return ""
