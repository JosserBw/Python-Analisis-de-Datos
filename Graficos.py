"""Genera el gráfico y el reporte PDF del análisis de aguacate."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import config
from src.io import cargar_excel
from src.report import generar_reporte_pdf
from src.transform import agrupar_conteo_municipios
from src.viz import crear_grafico_torta_departamentos


def main() -> None:
    """Ejecuta la generación del gráfico y del reporte."""
    config.ensure_dirs()

    try:
        archivo_excel = config.validate_input_file(config.ARCHIVO_ORIGINAL)
    except (FileNotFoundError, ValueError) as exc:
        raise SystemExit(f"Error: {exc}") from exc

    df = cargar_excel(archivo_excel)
    print("Base cargada correctamente.")
    print("Columnas disponibles:", df.columns.tolist())

    required = (config.COL_DEPARTAMENTO, config.COL_MUNICIPIO)
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise SystemExit(
            f"Faltan columnas requeridas: {', '.join(missing)}. "
            f"Columnas disponibles: {df.columns.tolist()}"
        )

    conteo_df = agrupar_conteo_municipios(df)
    print(conteo_df)

    archivo_grafico = crear_grafico_torta_departamentos(
        conteo_df,
        config.ARCHIVO_GRAFICO,
    )
    archivo_pdf = generar_reporte_pdf(
        conteo_df,
        archivo_grafico,
        config.ARCHIVO_PDF_REPORTE,
        abrir=False,
    )

    print(f"Archivos generados:\n- {archivo_grafico}\n- {archivo_pdf}")


if __name__ == "__main__":
    main()
