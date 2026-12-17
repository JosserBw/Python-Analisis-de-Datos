"""
Configuración centralizada de rutas y constantes del proyecto.
Evita side effects en import: usar `config.ensure_dirs()` explícitamente.
"""
from pathlib import Path
from typing import Final

# Raíz del proyecto (donde está este archivo)
ROOT_DIR: Final[Path] = Path(__file__).parent.resolve()

# Directorios de datos
DATA_RAW: Final[Path] = ROOT_DIR / "data" / "raw"
DATA_INTERIM: Final[Path] = ROOT_DIR / "data" / "interim"
DATA_PROCESSED: Final[Path] = ROOT_DIR / "data" / "processed"
REPORTS_DIR: Final[Path] = ROOT_DIR / "reports"
FIGURES_DIR: Final[Path] = ROOT_DIR / "figures"

# Archivos de entrada/salida (rutas relativas a ROOT_DIR)
ARCHIVO_ORIGINAL: Final[Path] = DATA_RAW / "Evaluaciones_Agropecuarias_Aguacate.xlsx"
ARCHIVO_LIMPIO: Final[Path] = DATA_INTERIM / "BDAguacateLimpio.xlsx"
ARCHIVO_SIN_CAMPOS: Final[Path] = DATA_INTERIM / "Base_modificada.xlsx"
ARCHIVO_ORDENADO: Final[Path] = DATA_INTERIM / "BDOrdenada.xlsx"
ARCHIVO_CONSULTA: Final[Path] = DATA_PROCESSED / "Consulta.xlsx"
ARCHIVO_GRAFICO: Final[Path] = FIGURES_DIR / "grafico_departamentos.png"
ARCHIVO_PDF_REPORTE: Final[Path] = REPORTS_DIR / "Reporte_Aguacate.pdf"
ARCHIVO_PDF_INFORME: Final[Path] = REPORTS_DIR / "Informe_Municipios.pdf"

# Columnas conocidas
COL_DEPARTAMENTO: Final[str] = "DEPARTAMENTO"
COL_MUNICIPIO: Final[str] = "MUNICIPIO"
COLUMNAS_A_ELIMINAR: Final[list[str]] = ["MUNICIPIO", "DEPARTAMENTO"]

# Municipios comunes para validación (basados en datos reales del archivo)
MUNICIPIOS_COMUNES: Final[list[str]] = [
    "MEDELLIN", "BOGOTA", "CALI", "BARRANQUILLA",
    "CARTAGENA", "CUCUTA", "BUCARAMANGA", "PEREIRA", "MANIZALES",
    "IBAGUE", "PASTO", "MONTERIA", "VILLAVICENCIO", "NEIVA",
    "ARMENIA", "PEREIRA", "MANIZALES", "TUNJA", "POPAYAN"
]

# Directorio base para validación de archivo personalizado
DEFAULT_INPUT_DIR: Final[Path] = DATA_RAW


def ensure_dirs() -> None:
    """Crea todos los directorios necesarios. Llamar explícitamente al iniciar."""
    for d in (DATA_RAW, DATA_INTERIM, DATA_PROCESSED, REPORTS_DIR, FIGURES_DIR):
        d.mkdir(parents=True, exist_ok=True)


def validate_input_file(ruta: Path | str) -> Path:
    """Valida que el archivo de entrada exista y sea legible."""
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {ruta}")
    if not ruta.is_file():
        raise ValueError(f"No es un archivo: {ruta}")
    if ruta.suffix.lower() not in (".xlsx", ".xls"):
        raise ValueError(f"Formato no soportado: {ruta.suffix} (use .xlsx o .xls)")
    return ruta