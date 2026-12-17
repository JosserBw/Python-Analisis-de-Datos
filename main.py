#!/usr/bin/env python3
"""
Pipeline principal de análisis de datos - Aguacate.
Orquesta: Cargar → Limpiar → Transformar → Visualizar → Reportar.

Uso:
    python main.py                    # Pipeline completo
    python main.py --paso cargar      # Solo cargar y explorar
    python main.py --pasos cargar limpiar agrupar visualizar reportar
    python main.py --paso consultar --municipio MEDELLIN
    python main.py --archivo data/raw/otro.xlsx
"""
import argparse
import logging
import sys
from pathlib import Path
from typing import Optional
import pandas as pd

# Asegurar que src esté en el path
sys.path.insert(0, str(Path(__file__).parent / "src"))

import config
from config import (
    ARCHIVO_ORIGINAL,
    ARCHIVO_LIMPIO,
    ARCHIVO_SIN_CAMPOS,
    ARCHIVO_ORDENADO,
    ARCHIVO_CONSULTA,
    ARCHIVO_GRAFICO,
    ARCHIVO_PDF_REPORTE,
    ARCHIVO_PDF_INFORME,
    COL_DEPARTAMENTO,
    COL_MUNICIPIO,
    MUNICIPIOS_COMUNES,
)
from src.io import cargar_excel, guardar_excel, info_dataframe
from src.cleaning import limpieza_completa, eliminar_columnas
from src.transform import (
    ordenar_por_columna,
    filtrar_por_valor,
    agrupar_conteo_municipios,
)
from src.viz import crear_grafico_torta_departamentos
from src.report import generar_reporte_pdf, generar_informe_pdf

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

# Constante para municipio por defecto (MEDELLIN existe en los datos)
MUNICIPIO_DEFAULT: str = "MEDELLIN"


def paso_cargar(archivo: Path = ARCHIVO_ORIGINAL) -> pd.DataFrame:
    """Paso 1: Cargar y explorar datos originales."""
    logger.info("=" * 60)
    logger.info("PASO 1: CARGA Y EXPLORACIÓN")
    logger.info("=" * 60)
    df = cargar_excel(archivo)
    info_dataframe(df, "Datos Originales")
    return df


def paso_limpiar(df_original: pd.DataFrame) -> pd.DataFrame:
    """Paso 2: Limpieza completa → guarda archivo limpio maestro (CON columnas de análisis)."""
    logger.info("=" * 60)
    logger.info("PASO 2: LIMPIEZA COMPLETA")
    logger.info("=" * 60)
    df_limpio = limpieza_completa(df_original, eliminar_cols=False)
    guardar_excel(df_limpio, ARCHIVO_LIMPIO)
    return df_limpio


def paso_eliminar_campos(df_limpio: pd.DataFrame) -> pd.DataFrame:
    """Paso 3: Eliminar columnas específicas (MUNICIPIO, DEPARTAMENTO) → guarda versión reducida."""
    logger.info("=" * 60)
    logger.info("PASO 3: ELIMINAR CAMPOS ESPECÍFICOS")
    logger.info("=" * 60)
    df_sin_campos = eliminar_columnas(df_limpio)
    guardar_excel(df_sin_campos, ARCHIVO_SIN_CAMPOS)
    return df_sin_campos


def paso_ordenar(df_limpio: pd.DataFrame) -> pd.DataFrame:
    """Paso 4: Ordenar por DEPARTAMENTO → guarda versión ordenada."""
    logger.info("=" * 60)
    logger.info("PASO 4: ORDENAMIENTO")
    logger.info("=" * 60)
    df_ordenado = ordenar_por_columna(df_limpio, COL_DEPARTAMENTO, ascending=True)
    guardar_excel(df_ordenado, ARCHIVO_ORDENADO)
    return df_ordenado


def paso_consultar(df_limpio: pd.DataFrame, municipio: str = MUNICIPIO_DEFAULT) -> pd.DataFrame:
    """Paso 5: Filtrar por municipio → guarda consulta."""
    logger.info("=" * 60)
    logger.info(f"PASO 5: CONSULTA - Municipio: {municipio}")
    logger.info("=" * 60)
    df_consulta = filtrar_por_valor(df_limpio, COL_MUNICIPIO, municipio)
    guardar_excel(df_consulta, ARCHIVO_CONSULTA)
    return df_consulta


def paso_agrupar(df_limpio: pd.DataFrame) -> pd.DataFrame:
    """Paso 6: Agrupar por departamento y contar municipios."""
    logger.info("=" * 60)
    logger.info("PASO 6: AGRUPACIÓN Y CONTEO")
    logger.info("=" * 60)
    conteo_df = agrupar_conteo_municipios(df_limpio)
    logger.info("\n%s", conteo_df.to_string(index=False))
    return conteo_df


def paso_visualizar(conteo_df: pd.DataFrame) -> Path:
    """Paso 7: Crear gráfico de torta."""
    logger.info("=" * 60)
    logger.info("PASO 7: VISUALIZACIÓN")
    logger.info("=" * 60)
    ruta_grafico = crear_grafico_torta_departamentos(conteo_df, ARCHIVO_GRAFICO)
    return ruta_grafico


def paso_reportar(conteo_df: pd.DataFrame, ruta_grafico: Path, abrir: bool = True) -> tuple[Path, Path]:
    """Paso 8: Generar reportes PDF."""
    logger.info("=" * 60)
    logger.info("PASO 8: GENERACIÓN DE REPORTES")
    logger.info("=" * 60)
    reporte = generar_reporte_pdf(conteo_df, ruta_grafico, ARCHIVO_PDF_REPORTE, abrir=False)
    informe = generar_informe_pdf(conteo_df, ARCHIVO_PDF_INFORME, abrir=abrir)
    return reporte, informe


def pipeline_completo(
    municipio_consulta: str = MUNICIPIO_DEFAULT,
    archivo_entrada: Path = ARCHIVO_ORIGINAL,
    abrir_pdf: bool = True,
) -> None:
    """
    Ejecuta el pipeline completo end-to-end con manejo de errores.

    Args:
        municipio_consulta: Municipio para filtrar en el paso de consulta
        archivo_entrada: Archivo Excel de entrada
        abrir_pdf: Si abrir el PDF final automáticamente
    """
    logger.info("\n🚀 INICIANDO PIPELINE COMPLETO DE ANÁLISIS - AGUACATE")
    logger.info("=" * 60)

    try:
        # Validar archivo de entrada
        config.validate_input_file(archivo_entrada)

        # Pipeline secuencial (cada paso usa la salida del anterior)
        df = paso_cargar(archivo_entrada)
        df_limpio = paso_limpiar(df)
        paso_eliminar_campos(df_limpio)
        paso_ordenar(df_limpio)
        paso_consultar(df_limpio, municipio_consulta)
        conteo_df = paso_agrupar(df_limpio)
        ruta_grafico = paso_visualizar(conteo_df)
        paso_reportar(conteo_df, ruta_grafico, abrir=abrir_pdf)

        logger.info("\n" + "=" * 60)
        logger.info("✅ PIPELINE COMPLETADO EXITOSAMENTE")
        logger.info("=" * 60)
        logger.info("📁 Archivos generados:")
        logger.info("   - Limpio:        %s", ARCHIVO_LIMPIO.relative_to(config.ROOT_DIR))
        logger.info("   - Sin campos:    %s", ARCHIVO_SIN_CAMPOS.relative_to(config.ROOT_DIR))
        logger.info("   - Ordenado:      %s", ARCHIVO_ORDENADO.relative_to(config.ROOT_DIR))
        logger.info("   - Consulta:      %s", ARCHIVO_CONSULTA.relative_to(config.ROOT_DIR))
        logger.info("   - Gráfico:       %s", ARCHIVO_GRAFICO.relative_to(config.ROOT_DIR))
        logger.info("   - Reporte PDF:   %s", ARCHIVO_PDF_REPORTE.relative_to(config.ROOT_DIR))
        logger.info("   - Informe PDF:   %s", ARCHIVO_PDF_INFORME.relative_to(config.ROOT_DIR))

    except FileNotFoundError as e:
        logger.exception("❌ Archivo no encontrado: %s", e)
        sys.exit(1)
    except ValueError as e:
        logger.exception("❌ Error de validación: %s", e)
        sys.exit(1)
    except Exception as e:
        logger.exception("❌ Error inesperado en pipeline: %s", e)
        sys.exit(1)


def _obtener_datos_limpios(
    df: Optional[pd.DataFrame],
    df_limpio: Optional[pd.DataFrame],
    archivo: Path,
) -> pd.DataFrame:
    """Carga y limpia los datos solo si aún no están disponibles."""
    if df_limpio is not None:
        return df_limpio
    if df is None:
        df = cargar_excel(archivo)
    return paso_limpiar(df)


def _obtener_conteo(
    df_limpio: pd.DataFrame,
    conteo_df: Optional[pd.DataFrame],
) -> pd.DataFrame:
    """Devuelve el conteo existente o lo calcula a partir de los datos limpios."""
    if conteo_df is not None:
        return conteo_df
    return agrupar_conteo_municipios(df_limpio)


def _ejecutar_pasos_individuales(
    pasos: list[str],
    archivo: Path,
    municipio: str,
    abrir_pdf: bool,
) -> None:
    """Ejecuta los pasos CLI seleccionados, resolviendo sus dependencias."""
    df: Optional[pd.DataFrame] = None
    df_limpio: Optional[pd.DataFrame] = None
    conteo_df: Optional[pd.DataFrame] = None
    ruta_grafico: Optional[Path] = None

    if "cargar" in pasos:
        df = paso_cargar(archivo)

    if "limpiar" in pasos:
        if df is None:
            df = cargar_excel(archivo)
        df_limpio = paso_limpiar(df)

    if "eliminar-campos" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        paso_eliminar_campos(df_limpio)

    if "ordenar" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        paso_ordenar(df_limpio)

    if "consultar" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        paso_consultar(df_limpio, municipio)

    if "agrupar" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        conteo_df = paso_agrupar(df_limpio)

    if "visualizar" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        conteo_df = _obtener_conteo(df_limpio, conteo_df)
        ruta_grafico = paso_visualizar(conteo_df)

    if "reportar" in pasos:
        df_limpio = _obtener_datos_limpios(df, df_limpio, archivo)
        conteo_df = _obtener_conteo(df_limpio, conteo_df)
        if ruta_grafico is None:
            ruta_grafico = crear_grafico_torta_departamentos(
                conteo_df,
                ARCHIVO_GRAFICO,
            )
        paso_reportar(conteo_df, ruta_grafico, abrir=abrir_pdf)


def main() -> None:
    """Punto de entrada CLI con argparse."""
    # Asegurar directorios al inicio
    config.ensure_dirs()

    parser = argparse.ArgumentParser(
        description="Pipeline de análisis de datos - Evaluaciones Agropecuarias Aguacate",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
Ejemplos:
  python main.py                              # Pipeline completo
  python main.py --paso cargar                # Solo cargar y explorar
  python main.py --paso limpiar               # Cargar + limpiar
  python main.py --paso consultar --municipio MEDELLIN
  python main.py --pasos cargar limpiar agrupar visualizar reportar
  python main.py --archivo data/raw/otro.xlsx # Archivo personalizado

Municipios comunes: {', '.join(MUNICIPIOS_COMUNES)}
        """,
    )

    parser.add_argument(
        "--paso", "--pasos",
        nargs="+",
        choices=[
            "cargar", "limpiar", "eliminar-campos", "ordenar",
            "consultar", "agrupar", "visualizar", "reportar", "completo"
        ],
        default=["completo"],
        help="Paso(s) a ejecutar (default: completo)"
    )
    parser.add_argument(
        "--municipio",
        default=MUNICIPIO_DEFAULT,
        help=f"Municipio para filtrar en paso 'consultar' (default: {MUNICIPIO_DEFAULT})"
    )
    parser.add_argument(
        "--archivo",
        type=Path,
        default=ARCHIVO_ORIGINAL,
        help=f"Archivo Excel de entrada (default: {ARCHIVO_ORIGINAL})"
    )
    parser.add_argument(
        "--no-abrir",
        action="store_true",
        help="No abrir PDF automáticamente al final"
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="INFO",
        help="Nivel de logging (default: INFO)"
    )

    args = parser.parse_args()

    # Configurar nivel de logging
    logging.getLogger().setLevel(args.log_level)

    # Validar archivo de entrada temprano
    try:
        ruta_archivo = args.archivo
        if not ruta_archivo.is_absolute():
            ruta_archivo = config.ROOT_DIR / ruta_archivo
        archivo_validado = config.validate_input_file(ruta_archivo)
    except (FileNotFoundError, ValueError) as e:
        logger.exception("❌ No se pudo validar el archivo: %s", e)
        sys.exit(1)

    pasos = args.paso

    if "completo" in pasos:
        pipeline_completo(
            municipio_consulta=args.municipio,
            archivo_entrada=archivo_validado,
            abrir_pdf=not args.no_abrir,
        )
        return

    try:
        _ejecutar_pasos_individuales(
            pasos,
            archivo_validado,
            args.municipio,
            abrir_pdf=not args.no_abrir,
        )

    except FileNotFoundError as e:
        logger.exception("❌ Archivo no encontrado: %s", e)
        sys.exit(1)
    except ValueError as e:
        logger.exception("❌ Error de validación: %s", e)
        sys.exit(1)
    except Exception as e:
        logger.exception("❌ Error inesperado: %s", e)
        sys.exit(1)


if __name__ == "__main__":
    main()