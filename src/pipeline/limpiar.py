import polars as pl


def limpiarOrdenes(ordenesCompra: pl.LazyFrame) -> pl.LazyFrame:
    return (
        ordenesCompra
            .filter(pl.col("Estado") == "Aceptada")
            .filter(pl.col("MontoTotalOC_PesosChilenos") > 1)
            .filter(pl.col("RutSucursal").is_not_null())
            .unique(subset=["Codigo"])
    )