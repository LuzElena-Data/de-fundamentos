demanda = {"03:00": 39500, "04:00": 38900, "05:00": 38200, "06:00": 38600, "07:00": 41000}

menor_hora = ""
menor_demanda = 999999

for hora, mwh in demanda.items():
  
    print (mwh,menor_demanda)
    if mwh < menor_demanda:
        menor_hora = hora
        menor_demanda = mwh

print(f"Hora de mayor demanda: {menor_hora} con {menor_demanda} MWh")