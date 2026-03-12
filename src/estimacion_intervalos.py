import pandas as pd
import numpy as np
from scipy import stats

# Cargar datos
df = pd.read_csv('data/estudiantes_saludables.csv')
activos = df[df['Actividad_Fisica'] == 'Activo']['Horas_Sueño']
sedentarios = df[df['Actividad_Fisica'] == 'Sedentario']['Horas_Sueño']

def calcular_niveles(datos, nombre):
    print(f"\n--- Intervalos para {nombre} ---")
    for conf in [0.90, 0.95, 0.99]:
        media = np.mean(datos)
        sem = stats.sem(datos)
        inter = stats.t.interval(conf, len(datos)-1, loc=media, scale=sem)
        ancho = inter[1] - inter[0]
        print(f"Confianza {int(conf*100)}%: ({inter[0]:.2f}, {inter[1]:.2f}) | Ancho: {ancho:.2f}")

calcular_niveles(activos, "ACTIVOS")
calcular_niveles(sedentarios, "SEDENTARIOS")