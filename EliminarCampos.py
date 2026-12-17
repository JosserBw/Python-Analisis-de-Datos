import pandas as pd
import os

try:
    # === 1️⃣ Rutas ===
    ruta_base = r"C:\Users\user\OneDrive\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Proyecto\AnalisisdeDatosProyecto\Proyecto_Python"
    archivo_entrada = os.path.join(ruta_base, "Evaluaciones_Agropecuarias_Aguacate.xlsx")
    archivo_salida = os.path.join(ruta_base, "Base_modificada.xlsx")

    # === 2️⃣ Cargar el archivo Excel ===
    df = pd.read_excel(archivo_entrada)
    print(f" Archivo cargado correctamente. Filas iniciales: {len(df)}, Columnas iniciales: {len(df.columns)}")

    # === 3️⃣ Eliminar filas completamente vacías ===
    df.dropna(how="all", inplace=True)
    print(f" Filas después de eliminar vacías: {len(df)}")

    # === 4️⃣ Mostrar nombres de columnas antes de eliminar ===
    print("\n Columnas originales:")
    print(df.columns.tolist())

    # === 5️⃣ Eliminar columnas específicas si existen ===
    columnas_a_eliminar = ['MUNICIPIO', 'DEPARTAMENTO']
    columnas_existentes = [col for col in columnas_a_eliminar if col in df.columns]

    if columnas_existentes:
        df.drop(columns=columnas_existentes, inplace=True)
        print(f"\n Columnas eliminadas: {columnas_existentes}")
    else:
        print("\n Ninguna de las columnas a eliminar existe en el archivo.")

    # === 6️⃣ Mostrar resumen final ===
    print(f"\n  Total de columnas finales: {len(df.columns)}")
    print("Primeras columnas actuales:")
    print(df.columns[:10].tolist())

    # === 7️⃣ Guardar el nuevo archivo Excel ===
    df.to_excel(archivo_salida, index=False)
    print(f"\n Base modificada guardada en:\n{archivo_salida}")

except Exception as e:
    print("Error al procesar el archivo:", str(e))
