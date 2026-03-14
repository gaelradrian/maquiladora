from entidades.maquiladora import Maquiladora

class Ingeniero(Maquiladora):
    
    def __init__(self, nombre, puesto, edad, curp, dias_trabajados, sueldo_base, area_de_ingenieria: str, bono_asistencia:float):
        super().__init__(nombre, puesto, edad, curp, dias_trabajados, sueldo_base)
        self.area_de_ingenieria = area_de_ingenieria
        self.bono_asistencia = bono_asistencia

    def calcular_sueldo_ingeniero(self) -> float:
        sueldo_diario = self.sueldo_base / 30
        sueldo = (sueldo_diario * self.dias_trabajados) + self.bono_asistencia
        return sueldo
    
