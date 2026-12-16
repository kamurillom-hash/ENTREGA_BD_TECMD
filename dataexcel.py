import pandas as pd

archivo_excel = r'C:\Users\kevim\Downloads\data1.xlsx'
excel = pd.ExcelFile(archivo_excel)
print("Hojas disponibles en el archivo:", excel.sheet_names)

df = pd.read_excel(archivo_excel, sheet_name='Data')

# Anulación (eliminación) de las columnas 'City' y 'Country'
df = df.drop(columns=['City', 'Country'])

print("\n--- Información del Dataset (sin City y Country) ---")
print(df.info())

print("\n--- Primeras 10 filas ---")
print(df.head(10))