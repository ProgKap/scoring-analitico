import polars as pl
from pathlib import Path


def cargarDatos() -> pl.LazyFrame:
    archivos = sorted(Path("data/raw").glob("*.csv"))

    frames = [
        pl.read_csv(
            archivo,
            separator=';',
            infer_schema_length=10000,
            encoding='utf8-lossy',
            null_values=['NA', 'N/A', '', 'null', 'NULL'],
            decimal_comma=True,
            ignore_errors=True,
        ).select([
            "RutSucursal",
            "NombreProveedor",
            "MontoTotalOC_PesosChilenos",
            "Codigo",
            "CodigoOrganismoPublico",
            "OrganismoPublico",
            "Estado",
            "FechaEnvio",
        ])
        for archivo in archivos
    ]

    return pl.concat(frames).lazy()