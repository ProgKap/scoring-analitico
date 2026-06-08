# src/model/evaluarModelo.py
from sklearn.metrics import silhouette_score
import numpy as np

def evaluarCalidadClusters(XEscalado: np.ndarray,
                            labels: np.ndarray) -> dict:
    """Evalúa qué tan bien separados están los grupos."""
    silhouette = silhouette_score(XEscalado, labels)
    return {
        "silhouette": round(silhouette, 4),
        # cerca de 1 = clusters bien separados
        # cerca de 0 = clusters solapados
    }