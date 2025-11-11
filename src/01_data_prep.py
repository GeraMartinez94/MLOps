# src/01_data_prep.py

import pandas as pd
import os
import sys

log_message = lambda msg: print(f"[INFO] {msg}")

OUTPUT_FILE_PATH = "data/raw/training_data.csv"

def prepare_data_local():
    """
    Crea un DataFrame simulado de documentos preprocesados (simulación de Feature Engineering).
    """
    log_message("Creando DataFrame simulado localmente (Clasificación de Prioridad).")
    
    # Simulación de datos: TEXT_FEATURE (longitud) y TARGET (prioridad)
    data = {
        "TEXT_FEATURE": [1200, 500, 950, 150, 800, 450, 1100, 200],
        "TARGET": ["High", "Low", "Medium", "Low", "Medium", "Low", "High", "Low"]
    }
    df = pd.DataFrame(data)
    
    # Crear la carpeta de salida si no existe
    os.makedirs(os.path.dirname(OUTPUT_FILE_PATH), exist_ok=True)
    
    # Guardar los datos preprocesados
    df.to_csv(OUTPUT_FILE_PATH, index=False)
    log_message(f"Datos preprocesados guardados localmente en: {OUTPUT_FILE_PATH}")


if __name__ == "__main__":
    try:
        prepare_data_local()
        log_message("01_data_prep completado. Los datos están listos para MLflow.")
        
    except Exception as e:
        log_message(f"Fallo en 01_data_prep. Detalle: {e}")
        sys.exit(1)# src/01_data_prep.py

import pandas as pd
import os
import sys

log_message = lambda msg: print(f"[INFO] {msg}")

OUTPUT_FILE_PATH = "data/raw/training_data.csv"

def prepare_data_local():
    """
    Crea un DataFrame simulado de documentos preprocesados (simulación de Feature Engineering).
    """
    log_message("Creando DataFrame simulado localmente (Clasificación de Prioridad).")
    
    # Simulación de datos: TEXT_FEATURE (longitud) y TARGET (prioridad)
    data = {
        "TEXT_FEATURE": [1200, 500, 950, 150, 800, 450, 1100, 200],
        "TARGET": ["High", "Low", "Medium", "Low", "Medium", "Low", "High", "Low"]
    }
    df = pd.DataFrame(data)
    
    # Crear la carpeta de salida si no existe
    os.makedirs(os.path.dirname(OUTPUT_FILE_PATH), exist_ok=True)
    
    # Guardar los datos preprocesados
    df.to_csv(OUTPUT_FILE_PATH, index=False)
    log_message(f"Datos preprocesados guardados localmente en: {OUTPUT_FILE_PATH}")


if __name__ == "__main__":
    try:
        prepare_data_local()
        log_message("01_data_prep completado. Los datos están listos para MLflow.")
        
    except Exception as e:
        log_message(f"Fallo en 01_data_prep. Detalle: {e}")
        sys.exit(1)