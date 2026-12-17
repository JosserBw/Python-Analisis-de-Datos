"""
Módulo de Entrada/Salida: carga y guardado de archivos Excel.
"""
from pathlib import Path
import pandas as pd
from config import ARCHIVO_ORIGINAL


def cargar_excel(ruta: Path | str = ARCHIVO_ORIGINAL) -> pd.DataFrame:
    """
    Carga un archivo Excel en un DataFrame.

    Args:
        ruta: Ruta al archivo .xlsx (por defecto el archivo original)

    Returns:
        DataFrame con los datos cargados

    Raises:
        FileNotFoundError: Si el archivo no existe
        ValueError: Si el archivo está vacío o corrupto
    """
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    df = pd.read_excel(ruta)
    if df.empty:
        raise ValueError(f"El archivo {ruta.name} está vacío")

    print(f"✅ Archivo cargado: {ruta.name} | Filas: {len(df)}, Columnas: {len(df.columns)}")
    return df


def guardar_excel(df: pd.DataFrame, ruta: Path | str, index: bool = False) -> Path:
    """
    Guarda un DataFrame en formato Excel.

    Args:
        df: DataFrame a guardar
        ruta: Ruta de salida
        index: Si incluir el índice

    Returns:
        Path del archivo guardado
    """
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(ruta, index=index)
    print(f"💾 Guardado: {ruta.name} | Filas: {len(df)}, Columnas: {len(df.columns)}")
    return ruta


def info_dataframe(df: pd.DataFrame, nombre: str = "DataFrame") -> None:
    """Imprime información básica del DataFrame."""
    print(f"\n--- {nombre} ---")
    print(f"Forma: {df.shape}")
    print(f"Columnas: {list(df.columns)}")
    print(f"Tipos:\n{df.dtypes}")
    print(f"Nulos:\n{df.isnull().sum()}")
    print(f"Duplicados: {df.duplicated().sum()}")