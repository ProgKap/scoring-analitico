import polars as pl

df = pl.read_csv(
    'data/raw/2025-1.csv',
    separator=';',
    n_rows=5,
    infer_schema_length=10000,
    encoding='latin1',
    null_values=['NA', 'N/A', '', 'null', 'NULL']
)

print(df.select([
    'RutSucursal',
    'NombreProveedor',
    'precioNeto',
    'totalLineaNeto',
    'CodigoLicitacion'
]).head(5))