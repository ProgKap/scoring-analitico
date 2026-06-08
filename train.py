from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from pipeline.cargaDatos        import cargarDatos
from pipeline.limpiar           import limpiarOrdenes
from pipeline.validarEsquema    import validarOrdenes
from features.construirFeatures import construirFeatures
from features.detectarAtipicos  import detectarAtipicos
from model.entrenarModelo       import entrenarScoringRiesgo
from model.reporteCalidad       import reporteCalidadModelo


def main() -> None:
    dirClean  = ROOT / "data" / "clean"
    dirOutput = ROOT / "data" / "output"
    dirClean.mkdir(parents=True,  exist_ok=True)
    dirOutput.mkdir(parents=True, exist_ok=True)

    # 1 · cargar y limpiar
    print("1) Cargando y limpiando datos...")
    ordenesLimpias = limpiarOrdenes(cargarDatos())

    # 2 · validar y guardar parquet limpio
    print("2) Validando esquema y guardando parquet...")
    datosValidados = validarOrdenes(ordenesLimpias)
    datosValidados.write_parquet(dirClean / "ordenes.parquet")
    print(f"   → {len(datosValidados):,} filas válidas")

    # 3 · features base
    print("3) Construyendo features de proveedores...")
    features = construirFeatures(datosValidados)
    print(f"   → {len(features):,} proveedores únicos")

    # 4 · detectar atípicos
    print("4) Calculando z-score de montos atípicos...")
    featuresFinal = detectarAtipicos(features)
    rutaFeatures  = dirOutput / "features_final.parquet"
    featuresFinal.write_parquet(rutaFeatures)

    # 5 · entrenar modelo y generar scores
    print("5) Entrenando Isolation Forest y generando scores...")
    scores    = entrenarScoringRiesgo(str(rutaFeatures))
    rutaScore = dirOutput / "scores.parquet"
    rutaCsv   = dirOutput / "scores.csv"
    scores.write_parquet(rutaScore)
    scores.write_csv(rutaCsv)

    # 6 · reporte de calidad
    arrScores = scores.select("scoreRiesgo").to_numpy().flatten()
    reporte   = reporteCalidadModelo(arrScores)


    print("\n✓ Entrenamiento completado.")
    print(f"  Scores parquet : {rutaScore}")
    print(f"  Scores CSV     : {rutaCsv}")
    print("\nResumen de calidad del modelo:")
    for key, value in reporte.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()