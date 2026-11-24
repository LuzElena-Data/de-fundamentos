
# Demanda eléctrica contra temperatura
Pipeline de datos que une, hora por hora la demanda eléctrica del estado de Texas, USA con la temperatura de Dallas, los carga a la base de datos PostgreSQL con el fin de analizarlos.

## La pregunta
Se requiere saber cómo cambia la demanda eléctrica conforme la temperatura aumenta o disminuye, para verificar el aumento o disminución de consumo eléctrico, esto sirve para poder tomar decisiones a futuro.

## Cómo funciona
1. `src/demanda.py`: Obtiene la demanda horaria de ERCOT desde la API de la EIA y la guarda en un archivo .csv
2. `src/clima_historico.py`: Obtiene la temperatura desde la API Open-Meteo y la guarda en un archivo .csv
3. `src/unir.py`: Lee ambos archivos csv, une los valores de demanda por hora y temperatura por hora.
4. `src/cargar.py`: Carga a la base de datos PostgreSQL; esta carga es idempotente.

Todo se ejecuta en orden con `bash pipeline.sh`.

## Fuentes de datos

- **Temperatura:** API de históricos de Open-Meteo (`https://archive-api.open-meteo.com/v1/archive`), temperatura por hora de Dallas, Texas, ciudad dentro de la zona de ERCOT.
- **Demanda:** API de la EIA (`https://api.eia.gov/v2/electricity/rto/region-data/data/`), demanda por hora de ERCOT, el operador de la red eléctrica de Texas.

Se descartó usar datos del CENACE (región Norte de México, para cruzarlos con el clima de Durango) por estos motivos:

- Solo muestra el día actual, sin histórico.
- No tiene descarga automática ni API.
- Indica que el uso de la información es solo demostrativo.

## Cómo correrlo

**Requisitos:** Python 3.12 o superior, PostgreSQL y Git.

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/LuzElena-Data/de-fundamentos
   ```
2. Crear y activar el entorno virtual, e instalar las librerías:
   ```bash
    py -m venv venv
    source venv/Scripts/activate
    pip install -r requirements.txt
   ```
3. Crear el archivo `.env` a partir de `.env.example` y llenar los valores.
4. Crear la base de datos `energia` y la tabla con `sql/crear_tabla_demanda_clima.sql`.
5. Ejecutar el pipeline:
   ```bash
    bash pipeline.sh
   ```

## Primeros hallazgos

Con 3 días de datos (1 al 3 de noviembre de 2026):

- **Hora de menor demanda:** alrededor de las 6:00 am, que también es la hora más fría del día.
- **Rampa de la mañana:** a partir de las 7:00 am la demanda empieza a subir rápido, cuando la gente empieza a activarse para sus actividades diarias.
- **Correlación:** la demanda y la temperatura tienen una correlación de 0.85.

> ⚠️ Correlación no implica causalidad: la demanda y la temperatura no dependen una de la otra, las dos suben y bajan según la hora del día.

## Próximos pasos

- Comparar días calurosos contra días fríos a la misma hora
- Programar el pipeline para que corra solo cada día
- Mostrar los datos en una grafica para ver el comportamiento de la demanda respecto a la temperatura

## Autora

Luz Elena Barboza — Desarrolladora de bases de datos (SQL Server, Oracle) en transición a Ingeniería de Datos.

[GitHub](https://github.com/LuzElena-Data)


