import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

# -----------------------------------------------------------
# 1. Cargar la base de datos
# -----------------------------------------------------------

df = pd.read_excel((r"C:\Users\Usuario\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Algortimos\Phyton\BD\Evaluaciones_Agropecuarias.xlsx"))

# -----------------------------------------------------------
# 2. Cantidad de municipios por departamento
# -----------------------------------------------------------

conteo = df.groupby("DEPARTAMENTO")["MUNICIPIO"].nunique()
conteo_df = conteo.reset_index()
conteo_df.columns = ["DEPARTAMENTO", "CANTIDAD_MUNICIPIOS"]

print(conteo_df)

# -----------------------------------------------------------
# 3. Crear informe PDF
# -----------------------------------------------------------

pdf_path = (r"C:\Users\Usuario\Desktop\CAPACITACION2025\TalentoTech-AnalisisdeDatos\Algortimos\Phyton\BD\Informe_Municipios.pdf")
doc = SimpleDocTemplate(pdf_path, pagesize=letter)
styles = getSampleStyleSheet()

story = []

# Título
titulo = Paragraph("INFORME DE MUNICIPIOS POR DEPARTAMENTO", styles["Title"])
story.append(titulo)
story.append(Spacer(1, 12))

# Texto descriptivo
texto = Paragraph(
    "Este informe presenta la cantidad de municipios registrados por cada departamento "
    "en la base de datos analizada.",
    styles["BodyText"]
)
story.append(texto)
story.append(Spacer(1, 12))

# -----------------------------------------------------------
# 4. Convertir el DataFrame en tabla para el PDF
# -----------------------------------------------------------

tabla_data = [conteo_df.columns.tolist()] + conteo_df.values.tolist()

tabla = Table(tabla_data)

tabla.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.gray),
    ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('GRID', (0,0), (-1,-1), 1, colors.black),
    ('BACKGROUND', (0,1), (-1,-1), colors.beige),
]))

story.append(tabla)
story.append(Spacer(1, 20))

# -----------------------------------------------------------
# 5. Generar el PDF
# -----------------------------------------------------------

doc.build(story)

print("PDF generado exitosamente en:", pdf_path)
# Verificar si existe realmente
import os
print("¿Existe el archivo?: ", os.path.exists(pdf_path))

# 👉 Abrir automáticamente el PDF (universal y seguro)
import subprocess, platform

if os.path.exists(pdf_path):
    if platform.system() == "Windows":
        try:
            os.startfile(pdf_path)
        except:
            subprocess.Popen(["explorer", pdf_path])
    elif platform.system() == "Darwin":  # Mac
        subprocess.Popen(["open", pdf_path])
    else:  # Linux
        subprocess.Popen(["xdg-open", pdf_path])
else:
    print("❌ Error: El archivo PDF no fue creado.")
