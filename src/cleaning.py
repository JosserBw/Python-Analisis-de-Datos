"""
Módulo de Limpieza: funciones para limpiar y depurar datos.
"""
import pandas as pd
from config import COLUMNAS_A_ELIMINAR


def eliminar_duplicados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Elimina filas duplicadas completamente idénticas.

    Args:
        df: DataFrame de entrada

    Returns:
        DataFrame sin duplicados
    """
    filas_antes = len(df)
    df_limpio = df.drop_duplicates()
    filas_despues = len(df_limpio)
    eliminados = filas_antes - filas_despues

    if eliminados > 0:
        print(f"🗑️ Duplicados eliminados: {eliminados} (de {filas_antes} a {filas_despues} filas)")
    else:
        print("✅ No se encontraron duplicados")

    return df_limpio


def eliminar_filas_vacias(df: pd.DataFrame, how: str = "all") -> pd.DataFrame:
    """
    Elimina filas que están completamente vacías (NaN en todas las columnas).

    Args:
        df: DataFrame de entrada
        how: 'all' = todas las columnas NaN, 'any' = al menos una NaN

    Returns:
        DataFrame sin filas vacías según criterio
    """
    filas_antes = len(df)
    df_limpio = df.dropna(how=how)
    filas_despues = len(df_limpio)
    eliminadas = filas_antes - filas_despues

    if eliminadas > 0:
        print(f"🗑️ Filas vacías eliminadas: {eliminadas} (how='{how}')")
    else:
        print(f"✅ No hay filas vacías (how='{how}')")

    return df_limpio


def eliminar_columnas(df: pd.DataFrame, columnas: list[str] | None = None) -> pd.DataFrame:
    """
    Elimina columnas específicas si existen en el DataFrame.

    Args:
        df: DataFrame de entrada
        columnas: Lista de nombres de columnas a eliminar (por defecto COLUMNAS_A_ELIMINAR)

    Returns:
        DataFrame sin las columnas especificadas
    """
    if columnas is None:
        columnas = COLUMNAS_A_ELIMINAR

    cols_existentes = [c for c in columnas if c in df.columns]
    cols_no_existentes = [c for c in columnas if c not in df.columns]

    if cols_existentes:
        df_limpio = df.drop(columns=cols_existentes)
        print(f"🗑️ Columnas eliminadas: {cols_existentes}")
    else:
        df_limpio = df
        print("ℹ️ Ninguna de las columnas a eliminar existe en el DataFrame")

    if cols_no_existentes:
        print(f"⚠️ Columnas no encontradas (omitidas): {cols_no_existentes}")

    return df_limpio


def limpieza_completa(df: pd.DataFrame, eliminar_cols: bool = False) -> pd.DataFrame:
    """
    Aplica el pipeline completo de limpieza estándar:
    1. Elimina filas completamente vacías
    2. Elimina duplicados
    3. Elimina columnas configuradas (MUNICIPIO, DEPARTAMENTO) - opcional (default: False)

    Args:
        df: DataFrame original
        eliminar_cols: Si True, elimina COLUMNAS_A_ELIMINAR (default: False para preservar columnas de análisis)

    Returns:
        DataFrame completamente limpio
    """
    print("\n🔄 Iniciando limpieza completa...")
    df = eliminar_filas_vacias(df, how="all")
    df = eliminar_duplicados(df)
    if eliminar_cols:
        df = eliminar_columnas(df)
    print(f"✅ Limpieza completa. Resultado: {len(df)} filas, {len(df.columns)} columnas")
    return df