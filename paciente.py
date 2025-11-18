from abc import ABC, abstractmethod

class Paciente(ABC):
    TASA_ADM_CLINICA = 0.05  # es equivalente al 5%

    def __init__(self, nombre: str, identificacion: int, costo_base: int, dias_hospitalizacion: int):
       # instancia para validar datos de paciente
        self.valido = True  
        

        #bloque de validaciones, asignaciones y manejo de errores"Excepciones"
        try:
            #Validaciones
            if not isinstance(nombre, str) or not nombre.strip():
                raise ValueError(" El nombre debe ser una cadena de texto no vacía.")
            if not isinstance(identificacion, str) or not identificacion.strip():
                raise TypeError(" La identificación debe ser una cadena de texto.")
            if costo_base < 0:
                raise ValueError(" El costo base no puede ser negativo.")
            if not isinstance(costo_base, (int, float)):
                raise TypeError(" El costo base debe ser un número entero.")
            if not isinstance(dias_hospitalizacion, int):
                raise TypeError(" Los días de hospitalización deben ser un número entero.")
            if dias_hospitalizacion <= 0:
                raise ValueError(" Los días de hospitalización no pueden ser negativos.")  

            #  Asignar valores 
            self._nombre = nombre
            self._identificacion = identificacion
            self._costo_base = costo_base
            self._dias_hospitalizacion = dias_hospitalizacion

        # Manejo de errores
        except (TypeError, ValueError) as e:
            print(f"Error al crear paciente: {e}")
            self.valido = False

    # definicion de funciones get
    def get_nombre(self):
        return self._nombre if self.valido else None

    def get_identificacion(self):
        return self._identificacion if self.valido else None

    def get_costo_base(self):
        return self._costo_base if self.valido else None
    
    def get_dias_hospitalizacion(self):
        return self._dias_hospitalizacion if self.valido else None
    
    # Método abstracto 
    @abstractmethod
    def calcular_costo(self):
        pass

    # metodod para calcular costo final
    def calcular_costo_final(self):
        if not self.valido:
            return 0.0
        try:
            costo = self.calcular_costo()
            if not isinstance(costo, (int, float)):
                raise TypeError(" El costo calculado no es numérico.")
            if costo < 0:
                raise ValueError(" El costo calculado no puede ser negativo.")
            return costo * (1 + self.TASA_ADM_CLINICA)
        except Exception as e:
            print(f"Error al calcular costo final: {e}")
            self.valido = False
            return 0.0

    # --- Mostrar información ---
    def mostrar_info(self):
        if not self.valido:
            return ""  
        try:
            costo_final = self.calcular_costo_final()
            return (f"Paciente: {self._nombre}\n (ID: {self._identificacion})\n -> "
                    f"Costo Final: ${costo_final:,.0f}")
        except Exception as e:
            print(f"Error al mostrar información del paciente: {e}")
            return ""
