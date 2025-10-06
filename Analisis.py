import pandas as pd
import numpy as np

# Cargar el dataset
df = pd.read_csv('Animal Dataset.csv')

# Función para limpiar valores: convierte rangos tipo '105-130' en promedios, y elimina texto no numérico 
def limpiar_valor(valor):
    if isinstance(valor, str):
        if '-' in valor:
            try:
                a, b = valor.split('-')
                return (float(a) + float(b)) / 2
            except:
                return np.nan
        elif valor.lower() in ['not applicable', 'n/a', 'na']:
            return np.nan
        else:
            try:
                return float(valor)
            except:
                return np.nan
    return valor

# Columnas numéricas que necesitan limpieza
columnas_numericas = ['Height (cm)', 'Weight (kg)', 'Gestation Period (days)', 'Top Speed (km/h)', 'Offspring per Birth']
for col in columnas_numericas:
    df[col] = df[col].apply(limpiar_valor)

# 📊 Resumen estadístico
print("📊 Resumen estadístico:")
print(df.describe(include='all'))

# 🔍 Tipos de datos por columna
print("\n🔍 Tipos de datos por columna:")
print(df.dtypes)

# 📌 Primeros y últimos registros
print("\n📌 Primeros registros:")
print(df.head())
print("\n📌 Últimos registros:")
print(df.tail())

# 📈 Estadísticas básicas
print("\n📈 Estadísticas básicas:")
print("Máximo:\n", df[columnas_numericas].max())
print("\nMínimo:\n", df[columnas_numericas].min())
print("\nDesviación estándar:\n", df[columnas_numericas].std())
print("\nMedia:\n", df[columnas_numericas].mean())
print("\nMediana:\n", df[columnas_numericas].median())

# 📌 Medidas estadísticas de una columna específica
columna = 'Weight (kg)'  # Puedes cambiarla por otra si lo deseas
print(f"\n📌 Medidas estadísticas para la columna '{columna}':")
print("Moda:", df[columna].mode()[0])
print("Mediana:", df[columna].median())
print("Media:", df[columna].mean())
print("Desviación estándar:", df[columna].std())