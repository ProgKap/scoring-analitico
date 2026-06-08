import polars as pl


def construirFeatures(datosValidados: pl.DataFrame) -> pl.DataFrame:
    return (
        datosValidados.group_by("RutSucursal")
            .agg(
                nombreProveedor  = pl.col("NombreProveedor").first(),
                volumen          = pl.col("MontoTotalOC_PesosChilenos").sum(),
                frecuencia       = pl.col("Codigo").n_unique(),
                nOrganismos      = pl.col("CodigoOrganismoPublico").n_unique(),
                montoPromedio    = pl.col("MontoTotalOC_PesosChilenos").mean(),
                montoMax         = pl.col("MontoTotalOC_PesosChilenos").max(),
                montoMin         = pl.col("MontoTotalOC_PesosChilenos").min(),
                # ratio max/min: proveedores con órdenes muy dispares son sospechosos
                ratioMaxMin      = pl.col("MontoTotalOC_PesosChilenos").max() /
                                   (pl.col("MontoTotalOC_PesosChilenos").min() + 1),
                # volumen por organismo: concentración real
                hhi              = ((pl.col("MontoTotalOC_PesosChilenos")
                                    / pl.col("MontoTotalOC_PesosChilenos").sum())
                                    .pow(2)).sum(),
                # órdenes por organismo: diversificación
                ordenesXOrganismo = pl.col("Codigo").n_unique() /
                                    pl.col("CodigoOrganismoPublico").n_unique(),
            )
            .filter(pl.col("volumen") > 0)
    )