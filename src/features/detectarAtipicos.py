import polars as pl


def detectarAtipicos(features: pl.DataFrame) -> pl.DataFrame:
    return features.with_columns(
        zMonto = ((pl.col("volumen") - pl.col("volumen").median())
                   / (pl.col("volumen").std() + 1e-9)).abs()
    )