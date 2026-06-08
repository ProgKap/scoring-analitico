import polars as pl
import pandera.polars as pa

esquemaOrdenes = pa.DataFrameSchema({
    "RutSucursal"               : pa.Column(str,   nullable=False),
    "NombreProveedor"           : pa.Column(str,   nullable=False),
    "MontoTotalOC_PesosChilenos": pa.Column(float, pa.Check.gt(0)),
})

def validarOrdenes(ordenesLimpias: pl.LazyFrame) -> pl.DataFrame:
    datos = ordenesLimpias.collect()
    esquemaOrdenes.validate(datos.head(10_000))
    return datos