import pandas as pd

# Ruta del archivo Excel
ruta_archivo = r"C:\Users\user\OneDrive\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Proyecto\AnalisisdeDatosProyecto\Proyecto_Python\Evaluaciones_Agropecuarias_Aguacate.xlsx"

# Cargar el archivo en un DataFrame
df = pd.read_excel(ruta_archivo)

# Confirmar carga de datos
print("Datos cargados exitosamente.")
print(f"Forma del DataFrame: {df.shape}")  # (filas, columnas)

# Mostrar primeras filas
print("\n Primeras 5 filas del DataFrame:")
print(df.head())

# Mostrar información general del DataFrame
print("\n--- Información general del DataFrame ---")
df.info()

# Mostrar estadísticas descriptivas (para columnas numéricas y categóricas)
print("\n--- Estadísticas descriptivas ---")
print(df.describe(include='all'))

# Comprobación rápida de valores nulos
print("\n--- Valores nulos por columna ---")
print(df.isnull().sum())
