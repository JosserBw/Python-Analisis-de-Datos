import pandas as pd

# Cargar el DataFrame desde Excel
df = pd.read_excel(r"C:\Users\Usuario\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Algortimos\Phyton\BD\Evaluaciones_Agropecuarias.xlsx")

# Código de consulta
consulta = df[df["MUNICIPIO"] == "SOACHA"]
print(consulta)

# Guardar la consulta en un nuevo Excel
consulta.to_excel(r"C:\Users\Usuario\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Algortimos\Phyton\BD\Consulta.xlsx", index=False)