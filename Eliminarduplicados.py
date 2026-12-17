import pandas as pd
import os

# === 1️⃣ Definir ruta del archivo de origen ===
ruta_base = r"C:\Users\user\OneDrive\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Proyecto\AnalisisdeDatosProyecto\Proyecto_Python"
archivo_entrada = os.path.join(ruta_base, "Evaluaciones_Agropecuarias_Aguacate.xlsx")

# === 2️⃣ Cargar el archivo Excel en un DataFrame ===
df = pd.read_excel(archivo_entrada)
print(f"Archivo cargado correctamente. Filas: {len(df)}, Columnas: {len(df.columns)}")

# === 3️⃣ Eliminar duplicados ===
df_clean = df.drop_duplicates()
filas_originales = len(df)
filas_limpias = len(df_clean)

print(f"Duplicados eliminados. Filas originales: {filas_originales}, Filas limpias: {filas_limpias}")
print(f"Registros eliminados: {filas_originales - filas_limpias}")

# === 4️⃣ Mostrar una vista previa de los datos limpios ===
print("\n Primeras filas del archivo limpio:")
print(df_clean.head())

# === 5️⃣ Guardar el archivo limpio ===
archivo_salida = os.path.join(ruta_base, "BDAguacateLimpio.xlsx")
df_clean.to_excel(archivo_salida, index=False)
print(f"\n Archivo limpio guardado como:\n{archivo_salida}")
