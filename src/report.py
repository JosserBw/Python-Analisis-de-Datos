"""
Módulo de Reportes: generación de PDFs con tablas y gráficos.
"""
from pathlib import Path
import pandas as pd
import platform
import subprocess
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from config import ARCHIVO_PDF_REPORTE, ARCHIVO_PDF_INFORME, COL_DEPARTAMENTO


def _crear_tabla_estilizada(data: list[list], header_color=colors.lightgreen) -> Table:
    """Crea una tabla con estilo estándar."""
    tabla = Table(data, hAlign='CENTER')
    tabla.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), header_color),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
    ]))
    return tabla


def _abrir_pdf(ruta: Path) -> bool:
    """Intenta abrir el PDF con el visor predeterminado del sistema."""
    if not ruta.exists():
        return False

    try:
        sistema = platform.system()
        if sistema == "Windows":
            import os
            os.startfile(ruta)  # type: ignore
        elif sistema == "Darwin":  # macOS
            subprocess.Popen(["open", str(ruta)])
        else:  # Linux
            subprocess.Popen(["xdg-open", str(ruta)])
        return True
    except Exception as e:
        print(f"⚠️ No se pudo abrir automáticamente: {e}")
        return False


def generar_reporte_pdf(
    conteo_df: pd.DataFrame,
    ruta_grafico: Path | str,
    ruta_salida: Path | str = ARCHIVO_PDF_REPORTE,
    titulo: str = "Reporte de Evaluaciones Agropecuarias - Aguacate",
    subtitulo: str = "Distribución de registros por departamento",
    abrir: bool = False
) -> Path:
    """
    Genera un PDF con tabla de datos y gráfico de torta incrustado.

    Args:
        conteo_df: DataFrame con DEPARTAMENTO y CANTIDAD_MUNICIPIOS
        ruta_grafico: Ruta al archivo de imagen del gráfico (.png)
        ruta_salida: Ruta del PDF de salida
        titulo: Título principal del reporte
        subtitulo: Subtítulo descriptivo
        abrir: Si abrir el PDF al terminar

    Returns:
        Path del PDF generado
    """
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    ruta_grafico = Path(ruta_grafico)

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(ruta_salida), pagesize=letter)
    story = []

    # Título
    story.append(Paragraph(f"<b>{titulo}</b>", styles["Title"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(subtitulo, styles["Heading2"]))
    story.append(Spacer(1, 12))

    # Tabla de datos
    data = [conteo_df.columns.tolist()] + conteo_df.values.tolist()
    tabla = _crear_tabla_estilizada(data, header_color=colors.lightgreen)
    story.append(tabla)
    story.append(Spacer(1, 24))

    # Gráfico
    if ruta_grafico.exists():
        story.append(Paragraph("Gráfico de distribución", styles["Heading2"]))
        story.append(Spacer(1, 12))
        story.append(Image(str(ruta_grafico), width=400, height=400))
    else:
        story.append(Paragraph(f"⚠️ Gráfico no encontrado: {ruta_grafico}", styles["Normal"]))

    # Construir PDF
    doc.build(story)
    print(f"📄 Reporte PDF generado: {ruta_salida.name}")

    if abrir:
        _abrir_pdf(ruta_salida)

    return ruta_salida


def generar_informe_pdf(
    conteo_df: pd.DataFrame,
    ruta_salida: Path | str = ARCHIVO_PDF_INFORME,
    titulo: str = "INFORME DE MUNICIPIOS POR DEPARTAMENTO",
    descripcion: str = (
        "Este informe presenta la cantidad de municipios registrados por cada departamento "
        "en la base de datos analizada."
    ),
    abrir: bool = True
) -> Path:
    """
    Genera un PDF simple solo con tabla (sin gráfico), estilo informe formal.

    Args:
        conteo_df: DataFrame con DEPARTAMENTO y CANTIDAD_MUNICIPIOS
        ruta_salida: Ruta del PDF de salida
        titulo: Título del informe
        descripcion: Texto descriptivo
        abrir: Si abrir el PDF al terminar

    Returns:
        Path del PDF generado
    """
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(ruta_salida), pagesize=letter)
    story = []

    # Título
    story.append(Paragraph(titulo, styles["Title"]))
    story.append(Spacer(1, 12))

    # Descripción
    story.append(Paragraph(descripcion, styles["BodyText"]))
    story.append(Spacer(1, 12))

    # Tabla con estilo formal
    data = [conteo_df.columns.tolist()] + conteo_df.values.tolist()
    tabla = Table(data, hAlign='CENTER')
    tabla.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.gray),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
    ]))
    story.append(tabla)
    story.append(Spacer(1, 20))

    doc.build(story)
    print(f"📄 Informe PDF generado: {ruta_salida.name}")

    if abrir:
        _abrir_pdf(ruta_salida)

    return ruta_salida