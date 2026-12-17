"""
Tests unitarios para el pipeline de análisis de datos - Aguacate.
Ejecutar: pytest tests/ -v
"""
import sys
from pathlib import Path
import pandas as pd
import pytest

# Asegurar que src esté en el path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import config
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
from src.viz import crear_grafico_torta_departamentos
from src.report import generar_reporte_pdf, generar_informe_pdf


@pytest.fixture(scope="session")
def df_original():
    """Carga el DataFrame original una vez por sesión de tests."""
    config.ensure_dirs()
    if not config.ARCHIVO_ORIGINAL.exists():
        pytest.skip("Archivo original no encontrado")
    return cargar_excel(config.ARCHIVO_ORIGINAL)


@pytest.fixture(scope="session")
def df_limpio(df_original):
    """DataFrame limpio (sin filas vacías, sin duplicados, CON columnas de análisis)."""
    return limpieza_completa(df_original, eliminar_cols=False)


@pytest.fixture(scope="session")
def df_sin_columnas(df_limpio):
    """DataFrame sin columnas MUNICIPIO/DEPARTAMENTO."""
    return eliminar_columnas(df_limpio)


@pytest.fixture(scope="session")
def conteo_df(df_limpio):
    """DataFrame agrupado por departamento con conteo de municipios."""
    return agrupar_conteo_municipios(df_limpio)


class TestConfig:
    """Tests de configuración."""

    def test_root_dir_exists(self):
        assert config.ROOT_DIR.exists()
        assert config.ROOT_DIR.is_dir()

    def test_directories_created(self):
        config.ensure_dirs()
        for d in [config.DATA_RAW, config.DATA_INTERIM, config.DATA_PROCESSED,
                  config.REPORTS_DIR, config.FIGURES_DIR]:
            assert d.exists(), f"Directorio no creado: {d}"

    def test_archivo_original_existe(self):
        assert config.ARCHIVO_ORIGINAL.exists(), "Archivo original no encontrado"


class TestIO:
    """Tests de entrada/salida."""

    def test_cargar_excel(self, df_original):
        assert isinstance(df_original, pd.DataFrame)
        assert len(df_original) > 0
        assert len(df_original.columns) > 0

    def test_guardar_excel(self, df_original, tmp_path):
        ruta = tmp_path / "test_output.xlsx"
        result = guardar_excel(df_original, ruta)
        assert result.exists()
        assert result == ruta
        # Verificar que se puede leer
        df_leido = pd.read_excel(ruta)
        assert len(df_leido) == len(df_original)


class TestCleaning:
    """Tests de limpieza."""

    def test_eliminar_duplicados(self, df_original):
        df_con_dup = pd.concat([df_original, df_original.iloc[:2]])
        df_sin_dup = eliminar_duplicados(df_con_dup)
        assert len(df_sin_dup) == len(df_original)

    def test_eliminar_filas_vacias(self):
        df = pd.DataFrame({"A": [1, 2, None], "B": [4, None, None]})
        df.loc[2] = [None, None]  # Fila completamente vacía
        df_limpio = eliminar_filas_vacias(df, how="all")
        assert len(df_limpio) == 2

    def test_eliminar_columnas(self, df_limpio):
        assert "MUNICIPIO" in df_limpio.columns
        assert "DEPARTAMENTO" in df_limpio.columns
        df_sin = eliminar_columnas(df_limpio)
        assert "MUNICIPIO" not in df_sin.columns
        assert "DEPARTAMENTO" not in df_sin.columns

    def test_limpieza_completa_preserva_columnas(self, df_original):
        df_limpio = limpieza_completa(df_original, eliminar_cols=False)
        assert "MUNICIPIO" in df_limpio.columns
        assert "DEPARTAMENTO" in df_limpio.columns
        assert len(df_limpio) == len(df_original)  # Sin duplicados ni vacías en datos reales

    def test_limpieza_completa_elimina_columnas(self, df_original):
        df_limpio = limpieza_completa(df_original, eliminar_cols=True)
        assert "MUNICIPIO" not in df_limpio.columns
        assert "DEPARTAMENTO" not in df_limpio.columns


class TestTransform:
    """Tests de transformación."""

    def test_ordenar_por_columna(self, df_limpio):
        df_ordenado = ordenar_por_columna(df_limpio, "DEPARTAMENTO")
        assert list(df_ordenado["DEPARTAMENTO"]) == sorted(df_limpio["DEPARTAMENTO"])

    def test_ordenar_columna_inexistente(self, df_limpio):
        with pytest.raises(ValueError, match="no existe"):
            ordenar_por_columna(df_limpio, "COLUMNA_INEXISTENTE")

    def test_filtrar_por_valor(self, df_limpio):
        # Usar un municipio que sabemos que existe
        municipios = df_limpio["MUNICIPIO"].unique()
        municipio_test = municipios[0]
        df_filtrado = filtrar_por_valor(df_limpio, "MUNICIPIO", municipio_test)
        assert len(df_filtrado) > 0
        assert all(df_filtrado["MUNICIPIO"] == municipio_test)

    def test_filtrar_valor_inexistente(self, df_limpio):
        df_filtrado = filtrar_por_valor(df_limpio, "MUNICIPIO", "MUNICIPIO_INEXISTENTE_XYZ")
        assert len(df_filtrado) == 0

    def test_agrupar_conteo_municipios(self, df_limpio):
        conteo = agrupar_conteo_municipios(df_limpio)
        assert "DEPARTAMENTO" in conteo.columns
        assert "CANTIDAD_MUNICIPIOS" in conteo.columns
        assert len(conteo) > 0
        # Verificar que está ordenado descendente por cantidad
        cantidades = conteo["CANTIDAD_MUNICIPIOS"].tolist()
        assert cantidades == sorted(cantidades, reverse=True)

    def test_agrupar_requiere_columnas(self, df_sin_columnas):
        with pytest.raises(ValueError, match="requerida"):
            agrupar_conteo_municipios(df_sin_columnas)


class TestViz:
    """Tests de visualización."""

    def test_crear_grafico_torta(self, conteo_df, tmp_path):
        ruta = tmp_path / "test_pie.png"
        result = crear_grafico_torta_departamentos(conteo_df, ruta)
        assert result.exists()
        assert result == ruta
        assert result.stat().st_size > 0

    def test_grafico_requiere_columnas(self, tmp_path):
        df_malo = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
        with pytest.raises(ValueError, match="DEPARTAMENTO"):
            crear_grafico_torta_departamentos(df_malo, tmp_path / "bad.png")


class TestReport:
    """Tests de generación de reportes."""

    def test_generar_reporte_pdf(self, conteo_df, tmp_path):
        ruta_grafico = tmp_path / "pie.png"
        crear_grafico_torta_departamentos(conteo_df, ruta_grafico)

        ruta_pdf = tmp_path / "reporte.pdf"
        result = generar_reporte_pdf(conteo_df, ruta_grafico, ruta_pdf, abrir=False)
        assert result.exists()
        assert result == ruta_pdf
        assert result.stat().st_size > 0

    def test_generar_informe_pdf(self, conteo_df, tmp_path):
        ruta_pdf = tmp_path / "informe.pdf"
        result = generar_informe_pdf(conteo_df, ruta_pdf, abrir=False)
        assert result.exists()
        assert result == ruta_pdf
        assert result.stat().st_size > 0


class TestPipelineIntegration:
    """Test de integración del pipeline completo."""

    def test_pipeline_completo_funciona(self, df_original, tmp_path):
        """Test que el pipeline completo se ejecuta sin errores."""
        # Este test verifica que los pasos se encadenan correctamente
        df_limpio = limpieza_completa(df_original, eliminar_cols=False)
        assert "MUNICIPIO" in df_limpio.columns
        assert "DEPARTAMENTO" in df_limpio.columns

        conteo = agrupar_conteo_municipios(df_limpio)
        assert len(conteo) > 0

        ruta_grafico = tmp_path / "pie.png"
        crear_grafico_torta_departamentos(conteo, ruta_grafico)
        assert ruta_grafico.exists()

        ruta_pdf = tmp_path / "reporte.pdf"
        generar_reporte_pdf(conteo, ruta_grafico, ruta_pdf, abrir=False)
        assert ruta_pdf.exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])