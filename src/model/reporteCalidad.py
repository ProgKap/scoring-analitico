import numpy as np
from sklearn.metrics import silhouette_score


def reporteCalidadModelo(scores: np.ndarray) -> dict:
    umbral70 = (scores >= 70).sum()
    umbral85 = (scores >= 85).sum()
    total    = len(scores)

    labels   = (scores >= 70).astype(int)

    if labels.sum() >= 10 and (labels == 0).sum() >= 10:
        silhouette     = silhouette_score(scores.reshape(-1, 1), labels)
        precisionProxy = round((silhouette + 1) / 2 * 100, 2)
    else:
        silhouette     = 0.0
        precisionProxy = 0.0

    return {
        "totalProveedores" : total,
        "enRiesgoAlto"     : int(umbral70),
        "pctRiesgoAlto"    : round(float(umbral70) / total * 100, 2),
        "enRiesgoCritico"  : int(umbral85),
        "pctRiesgoCritico" : round(float(umbral85) / total * 100, 2),
        "scorePromedio"    : round(float(scores.mean()), 2),
        "scoreMediana"     : round(float(np.median(scores)), 2),
        "silhouette"       : round(float(silhouette), 4),
        "precisionProxy_%" : precisionProxy,
    }