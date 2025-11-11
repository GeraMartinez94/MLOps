#!/bin/bash
# run_pipeline.sh
# Pipeline MLOps con MLflow y Scikit-learn

# Detener la ejecución si ocurre un error
set -e 

echo "--- 1. Instalando dependencias ---"
pip install -r requirements.txt

# --- Tareas de Pipeline ---
echo "--- 2. Ejecutando Preparación de Datos (Local) ---"
python src/01_data_prep.py

echo "--- 3. Ejecutando Entrenamiento y Registro del Modelo (MLflow) ---"
python src/02_train_and_register.py

echo "--- ✅ Pipeline MLOps completado con éxito. ---"

# --- Tareas de MLOps Post-Pipeline ---
echo "--- 4. Iniciando Interfaz de Usuario de MLflow (CTRL+C para detener) ---"
mlflow ui