import pandas as pd
import numpy as np

# Configuración
np.random.seed(42)
n = 100

# 1. Simulación del Diseño Muestral (Muestreo Estratificado)
grupos = ['Activo'] * 50 + ['Sedentario'] * 50
np.random.shuffle(grupos)

sueño = []
for g in grupos:
    if g == 'Activo':
        sueño.append(np.round(np.random.normal(7.6, 0.7), 1)) # Duermen más
    else:
        sueño.append(np.round(np.random.normal(6.3, 1.2), 1)) # Duermen menos

df = pd.DataFrame({
    'ID': range(1, n + 1),
    'Actividad_Fisica': grupos,
    'Horas_Sueño': sueño,
    'Facultad': np.random.choice(['Salud', 'Ingeniería', 'Artes', 'Derecho'], n)
})

# 2. Cálculos para el Informe
p_activo = len(df[df['Actividad_Fisica'] == 'Activo']) / n
p_duerme_mas_7 = len(df[df['Horas_Sueño'] > 7]) / n
p_interseccion = len(df[(df['Actividad_Fisica'] == 'Activo') & (df['Horas_Sueño'] > 7)]) / n
p_union = p_activo + p_duerme_mas_7 - p_interseccion
p_complementario_sueño = 1 - p_duerme_mas_7
p_condicional = p_interseccion / p_activo

# Guardar el archivo
df.to_csv('data/estudiantes_saludables.csv', index=False, encoding='utf-8-sig')

print(f"Probabilidades Calculadas:")
print(f"P(Activo): {p_activo}")
print(f"P(Sueño > 7): {p_duerme_mas_7}")
print(f"P(Intersección): {p_interseccion}")
print(f"P(Unión): {p_union}")
print(f"P(Complementario Sueño <= 7): {p_complementario_sueño}")
print(f"P(Condicional - Sueño > 7 dado que es Activo): {p_condicional}")