"""
Paquete src: módulos reutilizables para el pipeline de datos.
"""
from .io import cargar_excel, guardar_excel
from .cleaning import (
    eliminar_duplicados,
    eliminar_filas_vacias,
    eliminar_columnas,
    limpieza_completa,
)
from .transform import (
    ordenar_por_columna,
    filtrar_por_valor,
    agrupar_conteo_municipios,
)
from .viz import crear_grafico_torta_departamentos
from .report import generar_reporte_pdf, generar_informe_pdf

__all__ = [
    "cargar_excel",
    "guardar_excel",
    "eliminar_duplicados",
    "eliminar_filas_vacias",
    "eliminar_columnas",
    "limpieza_completa",
    "ordenar_por_columna",
    "filtrar_por_valor",
    "agrupar_conteo_municipios",
    "crear_grafico_torta_departamentos",
    "generar_reporte_pdf",
    "generar_informe_pdf",
]