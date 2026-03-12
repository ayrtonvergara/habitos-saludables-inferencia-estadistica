import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm

# Cargar los datos
df = pd.read_csv('data/estudiantes_saludables.csv')

# Configurar el estilo
plt.style.use('ggplot')
plt.figure(figsize=(10, 6))

# GRAFICO 1: Histograma y Campana de Gauss
sns.histplot(df['Horas_Sueño'], kde=True, color='skyblue', stat="density")
plt.title('Distribución de las Horas de Sueño (Modelo Normal)')
plt.xlabel('Horas de Sueño')
plt.ylabel('Densidad')

# Guardar el gráfico en la carpeta reports
plt.savefig('reports/distribucion_normal_sueño.png')
print("Gráfico de Distribución Normal guardado en reports/")
plt.show()

