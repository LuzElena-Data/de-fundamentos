alumno = {"nombre": "Ana", "calificacion": 92}
 #         llave    valor   llave          valor

print(alumno["nombre"])         # Ana
print(alumno["calificacion"])   # 92
alumno["grupo"] = "A"          # no existía → la agrega
alumno["calificacion"] = 95    # ya existía → la cambia
print(alumno)

del alumno["grupo"]
print(alumno)
print(len(alumno))
print("nombre" in alumno)    # True: "nombre" es una llave
print("Ana" in alumno)       # False: "Ana" es un valor, no una llave

for llave in alumno.keys():
    print(llave)

for valor in alumno.values():
    print(valor)

for llave, valor in alumno.items():
    print(llave, "→", valor)

#Ejemplos mios

ciudad = {"nombre": "Durango", "poblacion": 688697}

ciudad ["clima"]="seco"
ciudad ["poblacion"]=700000
print(ciudad["nombre"])        
print(ciudad["poblacion"]) 

print(ciudad)  

del ciudad["clima"]
print(ciudad)
print(len(ciudad))
print("nombre" in ciudad)    
print("Durango" in ciudad)       

print(ciudad, "\n")


demanda = {"05:00": 41200, "06:00": 40800, "07:00": 43500}

for llave in demanda.keys():
    print(llave)

for valor in demanda.values():
    print(valor)

for llave, valor in demanda.items():
    print(llave, "=", valor, "MWh")
