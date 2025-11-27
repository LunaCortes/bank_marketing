"""Script opcional para entrenar el modelo al inicio si no existe.

Este script puede ser llamado desde run_api.py o ejecutado manualmente.
Útil para Railway cuando no quieres entrenar manualmente.
"""

import sys
from pathlib import Path

from src.utils.config import MODELS_DIR, MODEL_FILE, PREPROCESSING_PIPELINE_FILE
from src.utils.logging_config import logger


def check_and_train_model():
    """Verifica si el modelo existe, y si no, lo entrena."""
    model_path = MODELS_DIR / MODEL_FILE
    preprocessor_path = MODELS_DIR / PREPROCESSING_PIPELINE_FILE
    
    if model_path.exists() and preprocessor_path.exists():
        logger.info("Modelo y preprocesador ya existen. Saltando entrenamiento.")
        return False
    
    logger.info("Modelo o preprocesador no encontrado. Iniciando entrenamiento...")
    
    try:
        # Importar aquí para evitar imports circulares
        from train_model import main as train_main
        train_main()
        logger.info("Entrenamiento completado exitosamente.")
        return True
    except Exception as e:
        logger.error(f"Error durante el entrenamiento: {e}", exc_info=True)
        logger.warning("La API iniciará sin modelo. Entrena manualmente con: python train_model.py")
        return False


if __name__ == "__main__":
    # Permitir ejecutar como script independiente
    success = check_and_train_model()
    sys.exit(0 if success else 1)

