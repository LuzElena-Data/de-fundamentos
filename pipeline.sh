#!/bin/bash
set -e

cd "$(dirname "$0")"
source venv/Scripts/activate

python src/demanda.py
python src/clima_historico.py
python src/unir.py
python src/cargar.py

echo "Pipeline terminado"