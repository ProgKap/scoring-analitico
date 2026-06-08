PESOS = {"hhi": 0.30, "zMonto": 0.30, "volumen": 0.20, "frecuencia": 0.20}

def calcularScoreRiesgo(featuresNormalizadas: dict) -> float:
    """Combina las señales normalizadas (0-1) en un score 0-100."""
    scoreCrudo = sum(
        valor * PESOS[nombre]
        for nombre, valor in featuresNormalizadas.items()
    )
    return round(scoreCrudo * 100, 1)