from entidades.maquiladora import Maquiladora

class Operador(Maquiladora):
    
    def __init__(self, nombre, puesto, edad, curp, dias_trabajados, sueldo_base, bono_asistencia: float, vales_de_gasolina: float):
        super().__init__(nombre, puesto, edad, curp, dias_trabajados, sueldo_base)
        self.bono_asistencia = bono_asistencia
        self.vales_de_gasolina = vales_de_gasolina

    def bono_asistencia_asistencia_perfecta(self):
        if self.dias_trabajados == 30:
            return 500
        elif self.dias_trabajados <30 and self.dias_trabajados >0 :
            print("No hay bono de asistencia")

    def calcular_sueldo_operador(self) -> float:
        sueldo = self.sueldo_base + self.bono_asistencia + self.vales_de_gasolina
        return sueldo