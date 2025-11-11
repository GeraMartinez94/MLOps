# src/02_train_and_register.py

import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import mlflow
import mlflow.sklearn

log_message = lambda msg: print(f"[INFO] {msg}")

# --- CONFIGURACIÓN DE MLflow ---
MLFLOW_EXPERIMENT_NAME = "Document_Priority_Classifier"
MODEL_NAME = "Document_Priority_Classifier_RF"
DATA_PATH = "data/raw/training_data.csv"

def train_and_register_model_mlflow():
    """
    Entrena un modelo RandomForest, registra parámetros, métricas y el modelo
    en el MLflow Tracking Server y Registry.
    """
    
    # 1. Cargar y dividir los datos
    log_message(f"Cargando datos desde: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)
    
    X = df[["TEXT_FEATURE"]]
    y = df["TARGET"]
    
    # Recordar tu instrucción: Usar .values.reshape(-1, 1) para features únicos en scikit-learn
    X = X.values.reshape(-1, 1)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # 2. Iniciar Experimento MLflow
    mlflow.set_experiment(MLFLOW_EXPERIMENT_NAME)
    
    # Definir parámetros del modelo
    n_estimators = 100
    max_depth = 5
    
    with mlflow.start_run(run_name="RandomForest_Run") as run:
        
        log_message("Iniciando entrenamiento con RandomForestClassifier y MLflow Tracking.")
        
        # Loguear Parámetros (MLflow Tracking)
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        
        # Entrenar el Modelo
        model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        model.fit(X_train, y_train)
        
        # Evaluar el Modelo
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Loguear Métricas (MLflow Tracking)
        mlflow.log_metric("accuracy", accuracy)
        log_message(f"Precisión del modelo: {accuracy:.4f}")

        # 3. Registrar el Modelo (MLflow Registry)
        log_message(f"Registrando modelo como {MODEL_NAME} en MLflow Model Registry.")
        mlflow.sklearn.log_model(
            sk_model=model, 
            artifact_path="model", 
            registered_model_name=MODEL_NAME
        )
        log_message("Modelo registrado con éxito. Abre http://127.0.0.1:5000 para verlo.")

if __name__ == "__main__":
    try:
        # Se asume que el usuario ejecuta 'mlflow ui' en otra terminal para ver el registro
        # Si no se define un tracking URI, MLflow usa ./mlruns/ (modo local)
        train_and_register_model_mlflow()
        log_message("Pipeline de MLOps de entrenamiento completado.")
        
    except Exception as e:
        log_message(f"Fallo en 02_train_and_register. Detalle: {e}")
        sys.exit(1)