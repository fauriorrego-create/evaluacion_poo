from paciente import Paciente

class PacienteUrgencias(Paciente):
    RECARGO_URGENCIAS = 50000  # cargo de urgencias fijo

    def __init__(self, nombre, identificacion, costo_base,dias_hospitalizacion, prioridad):
        # Llamar al constructor de la clase base
        super().__init__(nombre, identificacion, costo_base, dias_hospitalizacion)

        self.valido = self.valido
        #bloque de asignaciones, validaciones y manejo de errores
        try:
            #validaciones
            if not isinstance(prioridad, int):
                raise TypeError("❌ La prioridad debe ser un número entero.")
            if prioridad < 1 or prioridad > 5:
                raise ValueError("❌ La prioridad debe estar entre 1 y 5 (1 = leve, 5 = crítica).")

            #asignaciones
            self._prioridad = prioridad

        except (TypeError, ValueError) as e:
            print(f"Error al crear paciente de urgencias: {e}")
            self.valido = False

    #metodo calcular costo con validaciones y manejo de errores
    def calcular_costo(self):
        if not self.valido:
            return 0.0
        try:
            costo = self._costo_base + self.RECARGO_URGENCIAS 

            if costo < 0:
                raise ValueError("El costo calculado no puede ser negativo.")
            return costo
        except Exception as e:
            print(f"Error al calcular costo del paciente de urgencias: {e}")
            self.valido = False
            return 0.0

    #mostrar datos del paciente de urgencias
    def mostrar_info(self):
        
        if not self.valido:
            return ""
        try:
            costo_final = self.calcular_costo_final()
            return (f"Paciente: {self._nombre}\n (Urgencias - Prioridad {self._prioridad}) "
                    f"\n-> Costo Final: ${costo_final:,.0f}")
        except Exception as e:
            print(f"Error al mostrar información del paciente de urgencias: {e}")
            return ""
