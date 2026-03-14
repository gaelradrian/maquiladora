from entidades.operador import Operador
from entidades.ingeniero import Ingeniero
from entidades.maquiladora import Maquiladora

try:
    print("que tipo de empleado desea registrar operador o ingeniero")
    tipo = input().lower()
    if tipo == "operador":
        print("Ingrese su nombre: ")
        nombre = input()
        print("Ingrese su edad: ")
        edad = int(input())
        puesto = "Operador"
        print("Ingrese su curp: ")
        curp = input().upper()
        print("Cantidad de dias trabajados: ")
        dias_trabajados = int(input())
        print("Ingresa el sueldo base mensual")
        sueldo_base = float(input())
        print("Bono: ")
        bono_asistencia = float(input())
        print("Vales de gasolina: ")
        vales_de_gasolina = float(input())

        print("\nDatos del operador")
        op1 = Operador(nombre, edad, puesto, curp, dias_trabajados, sueldo_base, bono_asistencia, vales_de_gasolina)
        datos_empleado = op1.mostrar_datos()
        print(datos_empleado)


        empleado = Operador(nombre, edad, puesto, curp, dias_trabajados, sueldo_base, bono_asistencia, vales_de_gasolina)
        sueldo_total = empleado.calcular_sueldo_operador()
        print(f"Sueldo Total del operador: {sueldo_total}")

    elif tipo == "ingeniero":
        print("Ingrese su nombre: ")
        nombre = input()
        print("Ingrese su edad: ")
        edad = int(input())
        puesto = "Ingeniero"
        print("Ingrese su curp: ")
        curp = input()
        print("Cantidad de dias trabajados: ")
        dias_trabajados = int(input())
        print("Ingresa el sueldo base mensual: ")
        sueldo_base = float(input())
        print("Area de ingenieria: ")
        area_de_ingenieria = input()
        print("Bono: ")
        bono_asistencia = float(input())

        print("\nDatos del ingeniero")
        ing1 = Ingeniero(nombre, edad, puesto, curp, dias_trabajados, sueldo_base,area_de_ingenieria, bono_asistencia)
        datos_empleado = ing1.mostrar_datos()
        print(datos_empleado)
        

        empleado = Ingeniero(nombre, edad, puesto, curp, dias_trabajados, sueldo_base, bono_asistencia, area_de_ingenieria)
        sueldo_total = empleado.calcular_sueldo_ingeniero()
        print(f"Sueldo Total del ingeniero: {sueldo_total}")

except ValueError:
    print("Ingresa un valor correcto")