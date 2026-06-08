# Scoring Analítico

Un proyecto de scoring y detección de riesgo para proveedores basado en datos de órdenes de compra. Dashboard en Power BI con R.

<img width="1918" height="1080" alt="image" src="https://github.com/user-attachments/assets/83a38577-d118-4db8-b387-9ac202e30d2f" />


## Descripción general

Este repositorio contiene un pipeline de datos, construcción de features, detección de atípicos y un modelo de scoring de riesgo.

El flujo principal es:
1. Cargar datos crudos desde `data/raw`
2. Limpiar y validar las órdenes
3. Construir features por proveedor
4. Detectar variables atípicas
5. Entrenar el modelo y generar un score de riesgo

## Requisitos

| Elemento | Valor | Propósito |
| --- | --- | --- |
| Python | `>= 3.14` | Intérprete del proyecto |
| `.venv` | `Python virtual environment` | Aislado de dependencias |
| `requirements.txt` | Lista de paquetes | Instalación clara y reproducible |

## 📁 Estructura de archivos

| Ruta | Descripción |
| --- | --- |
| `data/raw/` | Archivos CSV originales de órdenes |
| `data/clean/` | Datos validados y limpios |
| `data/output/` | Features procesadas, scores y export CSV |
| `src/pipeline/` | Carga de datos, limpieza y validación |
| `src/features/` | Construcción de features y detección de atípicos |
| `src/model/` | Entrenamiento y evaluación de modelo |
| `train.py` | Script principal para entrenar y exportar resultados |
| `requirements.txt` | Dependencias del proyecto |

## Configuración inicial

Ejecuta estos pasos desde PowerShell en la raíz del proyecto:

```powershell
cd C:\scoring-analitico
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

> Si `.venv` no existe o quieres recrearlo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 🧠 Cómo entrenar el modelo

El proyecto ya incluye un comando sencillo para entrenar todo el pipeline.

### Comando de entrenamiento

```powershell
cd C:\scoring-analitico
.\.venv\Scripts\Activate.ps1
python train.py
```

### Qué hace `train.py`

- limpia y valida las órdenes
- guarda el parquet limpio en `data/clean/`
- construye las features por proveedor
- añade `zMonto` para detección de atípicos
- entrena el modelo de scoring
- exporta los resultados a:
  - `data/output/features.parquet`
  - `data/output/features_final.parquet`
  - `data/output/scores.parquet`
  - `data/output/scores.csv`

## 🧮 Resultados clave del último entrenamiento

Este proyecto ya ha logrado un entrenamiento completo con los siguientes indicadores:

- Filas leídas desde `data/raw/`: **65,797,849**
- Filas válidas tras limpieza y validación: **818,108**
- Proveedores únicos en el scoring: **55,163**
- Exportación exitosa de scores a:
  - `data/output/scores.parquet`
  - `data/output/scores.csv`

### Métricas de calidad del modelo

- Total de proveedores evaluados: **55,163**
- Proveedores en riesgo alto: **538** (`0.98 %`)
- Proveedores en riesgo crítico: **157** (`0.28 %`)
- Score promedio: **9.21**
- Score mediano: **4.4**
- Silhouette score: **0.8177**
- Precisión estimada: **90.88 %**

## �📊 Salida y uso en Power BI

Para Power BI, utiliza el archivo CSV generado:

- `data/output/scores.csv`

Ese archivo contiene la lista de proveedores y el `scoreRiesgo` listo para visualizaciones.

## ✅ Ejemplos de uso después del entrenamiento

| Paso | Comando | Resultado |
| --- | --- | --- |
| Ejecutar pipeline y modelo | `python train.py` | Crea archivos en `data/output/` |
| Verificar los scores | Abrir `data/output/scores.csv` | Data lista para Power BI |
| Importar a Power BI | Cargar CSV desde `data/output/` | Crear dashboards de riesgo |

## 💡 Recomendaciones para Power BI

- Importa el CSV en Power BI Desktop
- Usa `scoreRiesgo` como métrica principal
- Crea filtros por `rutProveedor` y rangos de riesgo
- Agrega visualizaciones tipo barra, línea y matriz para comparar proveedores

## 📌 Notas finales

- Asegúrate de ejecutar siempre con el entorno virtual activo
- Si cambias los datos de `data/raw/`, vuelve a correr `python train.py`
- El modelo está pensado para análisis exploratorio y scoring de riesgo antes de la visualización en Power BI
