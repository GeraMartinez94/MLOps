# 🌟 MLOps Pipeline: Clasificación de Prioridad de Documentos con MLflow

Este proyecto demuestra la experiencia en **Ingeniería de IA/ML** mediante la construcción de un pipeline de Machine Learning (MLOps) modular y reproducible, enfocado en el ciclo de vida completo del modelo.

Aunque el caso de uso se simula para la clasificación de documentos, la arquitectura está diseñada para ser compatible con plataformas **Lakehouse** como **Snowflake** y herramientas de **LLMOps**, cumpliendo con los requisitos clave de la vacante.

---

## 🎯 Requisitos Cubiertos

| Requisito de la Oferta | Implementación en el Proyecto |
| :--- | :--- |
| **Dominio de Python** | Uso de `scikit-learn` y `pandas`. |
| **Conocimiento de MLOps** | Implementación de **MLflow** para **Tracking, Registro y Gobernanza de Modelos**. |
| **Reentrenamiento y Monitoreo** | El MLflow **Model Registry** permite versionar modelos y facilita el despliegue de nuevas versiones. |
| **Pipelines de Datos (Simulación)** | Estructura modular y script `run_pipeline.sh` que simula la orquestación (como **Airflow** o **dbt**). |
| **Experiencia con Snowpark ML** | **(Concepto y Diseño):** El flujo modular está listo para ser migrado a `Snowpark ML` y desplegado como UDF/UDFT en Snowflake, tal como se plantea en la documentación interna de la fase 2. |

---

## 🛠️ Arquitectura del Pipeline y Tecnologías

El pipeline se divide en dos fases principales, orquestadas a través de scripts de Python:

### Fase 1: Preparación de Datos (`src/01_data_prep.py`)

* **Tecnología:** Python (Pandas).
* **Función:** Simula la etapa de **Feature Engineering** (ej. la extracción de características como la longitud o el sentimiento de un documento) que en un entorno real se haría con **dbt** o **Snowpark DataFrames** directamente en la capa de datos.
* **Resultado:** Archivo `data/raw/training_data.csv` listo para el entrenamiento.

### Fase 2: Entrenamiento, Tracking y Registro (`src/02_train_and_register.py`)

* **Tecnología:** Python, Scikit-learn, **MLflow**.
* **Función:**
    1.  Entrena un `RandomForestClassifier`.
    2.  Utiliza **MLflow Tracking** para registrar hiperparámetros y métricas (ej. `accuracy`).
    3.  Utiliza **MLflow Model Registry** para guardar el modelo bajo el nombre canónico **`Document_Priority_Classifier_RF` (Versión 1)**, creando un punto de control centralizado para la gobernanza de MLOps.

## 🚀 Cómo Ejecutar y Visualizar (Prueba de MLOps)

Para replicar el flujo de trabajo de MLOps:

1.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Ejecutar el Pipeline completo (Windows/PowerShell):**
    ```bash
    run_pipeline.bat
    ```
3.  **Verificación MLOps:** El script finalizará iniciando el servidor de MLflow. Navega a **`http://127.0.0.1:5000`** para:
    * Ver el **Experimento** registrado.
    * Inspeccionar los **Parámetros** utilizados para el entrenamiento.
    * Verificar que el modelo `Document_Priority_Classifier_RF` está en el **Model Registry**.