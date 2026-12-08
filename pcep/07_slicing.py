#frase = "data engineer en durango"

#print(frase.upper())
#print(frase.replace("durango", "Durango"))
#print(frase.count("n"))
#print(frase.split(" "))

linea = "2026-11-01T05,45231,18.4"

print(linea.split(","))

datos=linea.split(",")

numero=int(datos[1])

fecha = datos[0].split("T")

print(numero)
print(type(numero))

print(fecha[0])
#print(type(fecha))
