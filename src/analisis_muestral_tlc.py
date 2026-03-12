import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Cargar tus datos reales
df = pd.read_csv('data/estudiantes_saludables.csv')
datos_poblacionales = df['Horas_Sueño']

# 2. Generar Distribución Muestral (Tomar 1000 muestras de tamaño n=30)
promedios_muestrales = []
for _ in range(1000):
    muestra = datos_poblacionales.sample(30, replace=True)
    promedios_muestrales.append(muestra.mean())

# 3. Graficar Comparación
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

# Distribución de la Población (Tus 100 datos)
ax1.hist(datos_poblacionales, bins=15, color='skyblue', edgecolor='black')
ax1.set_title('Distribución Poblacional (n=100)')
ax1.set_xlabel('Horas de Sueño')

# Distribución Muestral (Los 1000 promedios)
ax2.hist(promedios_muestrales, bins=30, color='salmon', edgecolor='black')
ax2.set_title('Distribución Muestral de Medias (TLC)')
ax2.set_xlabel('Promedio de Horas')

plt.tight_layout()
plt.savefig('reports/comparacion_tlc.png')
plt.show()

print(f"Media de la población: {datos_poblacionales.mean():.2f}")
print(f"Media de las muestras: {np.mean(promedios_muestrales):.2f}")