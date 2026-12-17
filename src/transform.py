"""
Módulo de Transformación: ordenamiento, filtrado, agrupaciones.
"""
import pandas as pd
from config import COL_DEPARTAMENTO, COL_MUNICIPIO


def ordenar_por_columna(
    df: pd.DataFrame,
    columna: str = COL_DEPARTAMENTO,
    ascending: bool = True
) -> pd.DataFrame:
    """
    Ordena el DataFrame por una columna.

    Args:
        df: DataFrame de entrada
        columna: Nombre de la columna para ordenar
        ascending: True = ascendente, False = descendente

    Returns:
        DataFrame ordenado (copia)
    """
    if columna not in df.columns:
        raise ValueError(f"Columna '{columna}' no existe. Columnas: {list(df.columns)}")

    df_ordenado = df.sort_values(by=columna, ascending=ascending).reset_index(drop=True)
    print(f"🔃 Ordenado por '{columna}' ({'ascendente' if ascending else 'descendente'})")
    return df_ordenado


def filtrar_por_valor(
    df: pd.DataFrame,
    columna: str,
    valor: str | int | float
) -> pd.DataFrame:
    """
    Filtra filas donde una columna coincide con un valor exacto.

    Args:
        df: DataFrame de entrada
        columna: Nombre de la columna a filtrar
        valor: Valor a buscar (coincidencia exacta)

    Returns:
        DataFrame filtrado (copia)
    """
    if columna not in df.columns:
        raise ValueError(f"Columna '{columna}' no existe. Columnas: {list(df.columns)}")

    df_filtrado = df[df[columna] == valor].copy().reset_index(drop=True)
    print(f"🔍 Filtrado: {columna} == '{valor}' → {len(df_filtrado)} filas")
    return df_filtrado


def agrupar_conteo_municipios(df: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa por DEPARTAMENTO y cuenta municipios únicos.

    Args:
        df: DataFrame con columnas DEPARTAMENTO y MUNICIPIO

    Returns:
        DataFrame con columnas: DEPARTAMENTO, CANTIDAD_MUNICIPIOS
    """
    for col in (COL_DEPARTAMENTO, COL_MUNICIPIO):
        if col not in df.columns:
            raise ValueError(f"Columna requerida '{col}' no existe. Columnas: {list(df.columns)}")

    conteo = df.groupby(COL_DEPARTAMENTO)[COL_MUNICIPIO].nunique()
    conteo_df = conteo.reset_index()
    conteo_df.columns = [COL_DEPARTAMENTO, "CANTIDAD_MUNICIPIOS"]
    conteo_df = conteo_df.sort_values("CANTIDAD_MUNICIPIOS", ascending=False).reset_index(drop=True)

    print(f"📊 Agrupación por {COL_DEPARTAMENTO}: {len(conteo_df)} departamentos")
    return conteo_df