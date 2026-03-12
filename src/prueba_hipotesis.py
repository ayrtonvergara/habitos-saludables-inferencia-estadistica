import pandas as pd
from scipy import stats

# 1. Cargar datos
df = pd.read_csv('data/estudiantes_saludables.csv')
activos = df[df['Actividad_Fisica'] == 'Activo']['Horas_Sueño']
sedentarios = df[df['Actividad_Fisica'] == 'Sedentario']['Horas_Sueño']

# 2. Ejecutar t-test (Asumiendo varianzas distintas / Welch's t-test)
t_stat, p_valor = stats.ttest_ind(activos, sedentarios, equal_var=False)

print(f"--- RESULTADOS TEST DE HIPÓTESIS ---")
print(f"Estadístico t: {t_stat:.4f}")
print(f"p-valor: {p_valor:.10f}") # Mostramos muchos decimales

# 3. Decisión
alpha = 0.05
if p_valor < alpha:
    print("Veredicto: Rechazamos la Hipótesis Nula (H0). Hay diferencia significativa.")
else:
    print("Veredicto: No hay evidencia suficiente para rechazar H0.")