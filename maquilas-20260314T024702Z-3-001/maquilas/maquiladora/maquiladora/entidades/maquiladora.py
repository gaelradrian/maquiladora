class Maquiladora:
    
    def __init__(self,nombre: str, puesto: str, edad: int ,curp : str, dias_trabajados : int, sueldo_base: float):
        self.nombre = nombre
        self.puesto = puesto
        self.edad = edad
        self.curp = curp
        self.dias_trabajados = dias_trabajados
        self.sueldo_base = sueldo_base

    def calcular_sueldo_base(self):
        sueldo_diario = self.sueldo_base / 30
        return sueldo_diario * self.dias_trabajados
        
    def mostrar_datos(self):
        print(f"Nombre :{self.nombre}")
        print(f"Puesto:{self.puesto}")
        print(f"Edad:{self.edad}")
        print(f"CURP:{self.curp}")
        print(f"Dias trabajados:{self.dias_trabajados}")
        print(f"sueldo_base:{self.sueldo_base}")
            