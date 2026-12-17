#!/usr/bin/env python3
"""
Test rápido del pipeline - valida que los módulos importan y el flujo básico funciona.
Ejecutar: python test_pipeline.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import config
import pandas as pd

# 1. Verificar imports
print("🔍 Verificando imports...")
from src.io import cargar_excel, guardar_excel, info_dataframe
from src.cleaning import (
    eliminar_duplicados,
    eliminar_filas_vacias,
    eliminar_columnas,
    limpieza_completa,
)
from src.transform import (
    ordenar_por_columna,
    filtrar_por_valor,
    agrupar_conteo_municipios,
)
from src.viz import crear_grafico_torta_departamentos, crear_grafico_barras_departamentos
from src.report import generar_reporte_pdf, generar_informe_pdf

print("✅ Todos los módulos importan correctamente")

# 2. Verificar config
print("\n🔍 Verificando configuración...")
config.ensure_dirs()
print(f"   ROOT_DIR: {config.ROOT_DIR}")
print(f"   ARCHIVO_ORIGINAL: {config.ARCHIVO_ORIGINAL}")
print(f"   Existe: {config.ARCHIVO_ORIGINAL.exists()}")

# 3. Test rápido con datos sintéticos si no existe el archivo real
if not config.ARCHIVO_ORIGINAL.exists():
    print("\n⚠️ Archivo original no encontrado, creando datos de prueba...")
    df_test = pd.DataFrame({
        "DEPARTAMENTO": ["CUNDINAMARCA", "ANTIOQUIA", "CUNDINAMARCA", "VALLE", "ANTIOQUIA"],
        "MUNICIPIO": ["SOACHA", "MEDELLIN", "FUNZA", "CALI", "BELLO"],
        "HECTAREAS": [10.5, 25.3, 8.2, 15.0, 12.7],
        "PRODUCCION": [150, 400, 120, 280, 200],
    })
    config.ARCHIVO_ORIGINAL.parent.mkdir(parents=True, exist_ok=True)
    df_test.to_excel(config.ARCHIVO_ORIGINAL, index=False)
    print(f"✅ Datos de prueba creados en {config.ARCHIVO_ORIGINAL}")

# 4. Test carga
print("\n🔍 Test: Carga de datos...")
df = cargar_excel(config.ARCHIVO_ORIGINAL)
assert len(df) > 0, "DataFrame vacío"
assert "DEPARTAMENTO" in df.columns, "Falta DEPARTAMENTO"
assert "MUNICIPIO" in df.columns, "Falta MUNICIPIO"
print(f"✅ Carga OK: {len(df)} filas, {len(df.columns)} columnas")

# 5. Test limpieza
print("\n🔍 Test: Limpieza completa...")
df_limpio = limpieza_completa(df.copy(), eliminar_cols=True)
assert "MUNICIPIO" not in df_limpio.columns, "MUNICIPIO no eliminado"
assert "DEPARTAMENTO" not in df_limpio.columns, "DEPARTAMENTO no eliminado"
print(f"✅ Limpieza OK: {len(df_limpio)} filas, {len(df_limpio.columns)} columnas")

# 6. Test transformación (necesita columnas originales)
print("\n🔍 Test: Transformaciones (con df original)...")
df_limpio_con_cols = limpieza_completa(df.copy(), eliminar_cols=False)
conteo = agrupar_conteo_municipios(df_limpio_con_cols)
assert "DEPARTAMENTO" in conteo.columns
assert "CANTIDAD_MUNICIPIOS" in conteo.columns
assert len(conteo) > 0
print(f"✅ Agrupación OK: {len(conteo)} departamentos")

# 7. Test filtro
print("\n🔍 Test: Filtrado por municipio...")
df_filtrado = filtrar_por_valor(df_limpio_con_cols, "MUNICIPIO", "SOACHA")
print(f"✅ Filtrado OK: {len(df_filtrado)} filas para SOACHA")

# 8. Test ordenamiento
print("\n🔍 Test: Ordenamiento...")
df_ordenado = ordenar_por_columna(df_limpio_con_cols, "DEPARTAMENTO")
print(f"✅ Ordenamiento OK")

# 9. Test gráfico
print("\n🔍 Test: Generación de gráfico...")
ruta_grafico = config.FIGURES_DIR / "test_grafico.png"
crear_grafico_torta_departamentos(conteo, ruta_grafico)
assert ruta_grafico.exists()
print(f"✅ Gráfico OK: {ruta_grafico}")

# 10. Test PDF
print("\n🔍 Test: Generación de PDF...")
ruta_pdf = config.REPORTS_DIR / "test_reporte.pdf"
generar_reporte_pdf(conteo, ruta_grafico, ruta_pdf, abrir=False)
assert ruta_pdf.exists()
print(f"✅ PDF OK: {ruta_pdf}")

# 11. Test informe PDF
print("\n🔍 Test: Generación de informe PDF...")
ruta_informe = config.REPORTS_DIR / "test_informe.pdf"
generar_informe_pdf(conteo, ruta_informe, abrir=False)
assert ruta_informe.exists()
print(f"✅ Informe PDF OK: {ruta_informe}")

print("\n" + "=" * 60)
print("🎉 TODOS LOS TESTS PASARON - PIPELINE FUNCIONAL")
print("=" * 60)