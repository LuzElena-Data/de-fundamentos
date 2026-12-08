demanda = {"05:00": 41200, "06:00": 40800, "07:00": 43500, "08:00": 45100, "09:00": 44700}

mejor_hora = ""
mejor_demanda = 0

for hora, mwh in demanda.items():
    if mwh > mejor_demanda:
        mejor_hora = hora
        mejor_demanda = mwh

print(f"Hora de mayor demanda: {mejor_hora} con {mejor_demanda} MWh")