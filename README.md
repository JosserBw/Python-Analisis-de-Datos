# 📊 Análisis de Datos - Evaluaciones Agropecuarias de Aguacate

Proyecto modular para análisis de datos agropecuarios con pipeline completo: **carga → limpieza → transformación → visualización → reportes**.

## 🚀 Inicio Rápido

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Colocar datos
Ubica el archivo `Evaluaciones_Agropecuarias_Aguacate.xlsx` en:
```
data/raw/Evaluaciones_Agropecuarias_Aguacate.xlsx
```

### 3. Ejecutar

**Opción A: Pipeline completo (recomendado)**
```bash
python main.py
```

**Opción B: Interfaz gráfica**
```bash
python Menu.py
```

**Opción C: Pasos individuales**
```bash
# Solo cargar y explorar
python main.py --paso cargar

# Pipeline personalizado
python main.py --pasos cargar limpiar agrupar visualizar reportar

# Consultar municipio específico (ej. MEDELLIN, CALI, BUCARAMANGA)
python main.py --paso consultar --municipio MEDELLIN
```

## 📁 Estructura del Proyecto

```
Proyecto_Python/
├── main.py                 # Pipeline principal (CLI)
├── Menu.py                 # Interfaz gráfica PyQt5
├── config.py               # Rutas y constantes centralizadas
├── requirements.txt        # Dependencias
├── README.md               # Este archivo
├── data/
│   ├── raw/                # Datos originales (input)
│   ├── interim/            # Datos intermedios (limpios, ordenados, etc.)
│   └── processed/          # Resultados finales (consultas)
├── reports/                # PDFs generados
├── figures/                # Gráficos generados
└── src/                    # Módulos reutilizables
    ├── __init__.py
    ├── io.py               # Carga/guardado Excel
    ├── cleaning.py         # Limpieza (duplicados, nulos, columnas)
    ├── transform.py        # Ordenar, filtrar, agrupar
    ├── viz.py              # Gráficos matplotlib
    └── report.py           # PDFs con reportlab
```

## 🔧 Pipeline de Datos

| Paso | Script/Función | Entrada | Salida | Descripción |
|------|----------------|---------|--------|-------------|
| 1 | `cargar_excel()` | `data/raw/...xlsx` | DataFrame | Carga y exploración inicial |
| 2 | `limpieza_completa()` | DataFrame original | `data/interim/BDAguacateLimpio.xlsx` | Elimina filas vacías y duplicados (preserva columnas de análisis) |
| 3 | `eliminar_columnas()` | DataFrame limpio | `data/interim/Base_modificada.xlsx` | Versión sin MUNICIPIO/DEPARTAMENTO (paso separado) |
| 4 | `ordenar_por_columna()` | DataFrame limpio | `data/interim/BDOrdenada.xlsx` | Ordenado por DEPARTAMENTO |
| 5 | `filtrar_por_valor()` | DataFrame limpio | `data/processed/Consulta.xlsx` | Filtrado por municipio (ej. SOACHA) |
| 6 | `agrupar_conteo_municipios()` | DataFrame limpio | DataFrame | Conteo de municipios únicos por DEPARTAMENTO |
| 7 | `crear_grafico_torta_departamentos()` | DataFrame agrupado | `figures/grafico_departamentos.png` | Gráfico de torta |
| 8 | `generar_reporte_pdf()` / `generar_informe_pdf()` | DataFrame + gráfico | `reports/*.pdf` | Reportes PDF |

## 💡 Uso como Librería

Los módulos en `src/` son importables y reutilizables:

```python
from src.io import cargar_excel, guardar_excel
from src.cleaning import limpieza_completa
from src.transform import agrupar_conteo_municipios, filtrar_por_valor
from src.viz import crear_grafico_torta_departamentos
from src.report import generar_reporte_pdf

# Tu propio script personalizado
df = cargar_excel("mi_archivo.xlsx")
df_limpio = limpieza_completa(df)
conteo = agrupar_conteo_municipios(df_limpio)
crear_grafico_torta_departamentos(conteo, "mi_grafico.png")
generar_reporte_pdf(conteo, "mi_grafico.png", "mi_reporte.pdf")
```

## 🧪 Testing (Opcional)

```bash
# Instalar pytest
pip install pytest

# Ejecutar tests (cuando existan)
pytest tests/
```

## 📋 Requisitos

- Python 3.9+
- Ver `requirements.txt` para dependencias exactas

## 🐛 Solución de Problemas

| Problema | Solución |
|----------|----------|
| `ModuleNotFoundError: src` | Ejecuta desde la raíz del proyecto: `python main.py` |
| `FileNotFoundError: data/raw/...` | Coloca el Excel en `data/raw/` o usa `--archivo ruta/archivo.xlsx` |
| PyQt5 no inicia en Linux | `sudo apt-get install python3-pyqt5` o `pip install PyQt5` |
| PDF no se abre automático | Revisa `reports/` manualmente; la generación sí funciona |

## 📄 Licencia

Proyecto educativo - Talento Tech 2025