from paciente import Paciente

class PacienteGeneral(Paciente):
    def __init__(self, nombre, identificacion, costo_base, dias_hospitalizacion, tipo_consulta, descuento_eps):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, identificacion, costo_base, dias_hospitalizacion)
        # verificacion de datos validos
        self.valido = self.valido  
        #bloque de asignaciones, validaciones y manejo de errores
        try:
            #validaciones
            if not isinstance(tipo_consulta, str) or tipo_consulta.strip() == "":
                raise ValueError(" El tipo de consulta debe ser una cadena de texto no vacía.")
            if not isinstance(descuento_eps, (int, float)):
                raise TypeError(" El descuento de la EPS debe ser un número.")
            if not (0 <= descuento_eps <= 1):
                raise ValueError(" El descuento de la EPS debe estar entre 0 y 1 (por ejemplo, 0.20 para 20%).")

            #asignaciones
            self._tipo_consulta = tipo_consulta
            self._descuento_eps = descuento_eps
        #manejo de errores
        except (TypeError, ValueError) as e:
            print(f"Error al crear paciente general: {e}")
            self.valido = False  

    # metodo para calcular costo con validaciones y manejo de errores
    def calcular_costo(self):
       
        if not self.valido:
            return 0.0
        try:
            costo = self._costo_base * (1 - self._descuento_eps)
            if costo < 0:
                raise ValueError(" El costo calculado no puede ser negativo.")
            return costo
        except Exception as e:
            print(f"Error al calcular costo del paciente general: {e}")
            self.valido = False
            return 0.0

    #mostrar datos del paciete general
    def mostrar_info(self):
        if not self.valido:
            return ""
        try:
            costo_final = self.calcular_costo_final()
            return (f"Paciente: {self._nombre}\n (General - {self._tipo_consulta}) "
                    f"\n-> Costo Final: ${costo_final:,.0f}")
        except Exception as e:
            print(f"Error al mostrar información del paciente general: {e}")
            return ""
