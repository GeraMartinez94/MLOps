# src/utils.py

from snowflake.snowpark import Session
import os
from typing import Dict

def get_snowpark_session() -> Session:
    """
    Crea y devuelve una sesión de Snowpark usando variables de entorno para las credenciales.
    """
    try:
        # Los parámetros se cargan desde variables de entorno (la práctica recomendada de seguridad)
        connection_parameters = {
            "account": os.environ["SF_ACCOUNT"],
            "user": os.environ["SF_USER"],
            "password": os.environ["SF_PASSWORD"], 
            "role": os.environ.get("SF_ROLE", "SYSADMIN"),
            "warehouse": os.environ["SF_WAREHOUSE"],
            "database": os.environ["SF_DATABASE"],
            "schema": os.environ["SF_SCHEMA"]
        }
        return Session.builder.configs(connection_parameters).create()
    except KeyError as e:
        # Instrucción para el usuario si faltan variables
        print(f"\n[ERROR] Falta la variable de entorno: {e}. ")
        print("Por favor, ejecuta: export SF_ACCOUNT='...'")
        raise
    except Exception as e:
        print(f"[ERROR] Fallo al crear la sesión de Snowpark: {e}")
        raise

def log_message(message: str):
    """Función de utilidad para el logging."""
    print(f"[INFO] {message}")