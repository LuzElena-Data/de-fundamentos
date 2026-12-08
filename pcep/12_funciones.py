def duplicar(x):
    return x * 2

print(duplicar(5))
print(duplicar(10))


def mwh_a_gwh(x):
    return x/1000

print(mwh_a_gwh(45100))
print(mwh_a_gwh(38200))


def con_return(x):
    return x * 2

def con_print(x):
    print(x * 2)

a = con_return(5)
b = con_print(5)

print("a vale:", a)
print("b vale:", b)


def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}"

print(saludar("Luz"))
print(saludar("Luz", "Buenas tardes"))

def convertir(mwh, unidad="GWh"):
    if unidad == "GWh":
        return mwh / 1000
    elif unidad == "KWh":
        return mwh * 1000
    else:
        raise ValueError(f"Unidad no válida: {unidad}")

print(convertir(45100))          # 45.1
print(convertir(45100, "KWh"))   # 45100000

def calcular():
    total = 100
    print("dentro:", total)

calcular()

x = 5

def cambiar():
    x = 99
    print("dentro:", x)

cambiar()
print("fuera:", x)

demandas = [41200, 40800, 43500, 45100, 44700]

def promedio(lista):
    total=0
    for valor in lista:
        total=total+valor
    return total/len(lista)

resultado = promedio(demandas)
print(f"Demanda promedio: {resultado} MWh")
