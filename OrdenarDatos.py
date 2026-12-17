import pandas as pd

# Ruta del archivo
ruta = ((r"C:\Users\Usuario\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Algortimos\Phyton\BD\Evaluaciones_Agropecuarias.xlsx"))

# Cargar el archivo Excel en un DataFrame
df = pd.read_excel(ruta)

# Mostrar primeras filas
print("Primeras filas del DataFrame:")
print(df.head())

# Ordenar por una columna (ejemplo: Departamento)
df_ordenado = df.sort_values(by="DEPARTAMENTO", ascending=True)

# Mostrar DataFrame ordenado
print("\nDataFrame ordenado por Departamento:")
print(df_ordenado.head(20))