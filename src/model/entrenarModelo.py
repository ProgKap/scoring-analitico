from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import RobustScaler
import polars as pl
import numpy as np


def entrenarScoringRiesgo(featuresPath: str) -> pl.DataFrame:
    features = pl.read_parquet(featuresPath)

    columnasModelo = [
        "volumen", "frecuencia", "hhi", "zMonto",
        "ratioMaxMin", "ordenesXOrganismo", "nOrganismos",
    ]
    X         = features.select(columnasModelo).to_numpy()
    scaler    = RobustScaler()
    XEscalado = scaler.fit_transform(X)

    modelo = IsolationForest(
        n_estimators=200,
        contamination=0.05,
        random_state=42,
        n_jobs=-1
    )
    modelo.fit(XEscalado)

    scoresCrudos = modelo.score_samples(XEscalado)

    def normalizar(s: np.ndarray) -> np.ndarray:
        return (s - s.min()) / (s.max() - s.min() + 1e-9)

    scoresRiesgo = ((1 - normalizar(scoresCrudos)) * 100).round(1)
    prediccion   = (scoresRiesgo >= 70).astype(int)

    return (
        features
            .with_columns(
                scoreRiesgo = pl.Series(scoresRiesgo),
                esAnomalo   = pl.Series(prediccion),
            )
            .sort("scoreRiesgo", descending=True)
    )