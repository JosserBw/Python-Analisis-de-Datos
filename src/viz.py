"""
Módulo de Visualización: creación de gráficos.
"""
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
from config import ARCHIVO_GRAFICO, COL_DEPARTAMENTO


def crear_grafico_torta_departamentos(
    conteo_df: pd.DataFrame,
    ruta_salida: Path | str = ARCHIVO_GRAFICO,
    titulo: str = "Distribución por Departamento",
    figsize: tuple = (9, 9),
    dpi: int = 300
) -> Path:
    """
    Crea un gráfico de torta (pie chart) de la distribución por departamento.

    Args:
        conteo_df: DataFrame con columnas DEPARTAMENTO y CANTIDAD_MUNICIPIOS
        ruta_salida: Ruta donde guardar la imagen
        titulo: Título del gráfico
        figsize: Tamaño de la figura (ancho, alto)
        dpi: Resolución de la imagen

    Returns:
        Path del archivo guardado
    """
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    # Validar columnas
    if COL_DEPARTAMENTO not in conteo_df.columns or "CANTIDAD_MUNICIPIOS" not in conteo_df.columns:
        raise ValueError("conteo_df debe tener columnas 'DEPARTAMENTO' y 'CANTIDAD_MUNICIPIOS'")

    plt.figure(figsize=figsize)
    plt.pie(
        conteo_df["CANTIDAD_MUNICIPIOS"],
        labels=conteo_df[COL_DEPARTAMENTO],
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.80,
        labeldistance=1.10
    )
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=dpi, bbox_inches='tight')
    plt.close()

    print(f"📈 Gráfico guardado: {ruta_salida.name}")
    return ruta_salida


def crear_grafico_barras_departamentos(
    conteo_df: pd.DataFrame,
    ruta_salida: Path | str,
    titulo: str = "Municipios por Departamento",
    figsize: tuple = (10, 6),
    dpi: int = 300
) -> Path:
    """
    Crea un gráfico de barras horizontales (alternativa al pie chart).
    """
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    df_plot = conteo_df.sort_values("CANTIDAD_MUNICIPIOS", ascending=True)

    plt.figure(figsize=figsize)
    plt.barh(df_plot[COL_DEPARTAMENTO], df_plot["CANTIDAD_MUNICIPIOS"], color="#3A7BD5")
    plt.xlabel("Cantidad de Municipios")
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(ruta_salida, dpi=dpi, bbox_inches='tight')
    plt.close()

    print(f"📊 Gráfico de barras guardado: {ruta_salida.name}")
    return ruta_salida