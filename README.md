# Análisis Estadístico: Hábitos Saludables e Inferencia

Este proyecto aplica técnicas de estadística descriptiva e inferencial para analizar el impacto de la actividad física en las horas de sueño de una muestra de 100 estudiantes. El objetivo es validar mediante datos si existe una diferencia significativa entre estudiantes activos y sedentarios.

## 📁 Estructura del Repositorio

El proyecto se organiza en las siguientes carpetas:

* **`data/`**: Contiene el dataset simulado `estudiantes_saludables.csv`.
* **`reports/`**: Visualizaciones clave generadas durante el análisis.
* **`src/`**: Código fuente en Python:
    * `generar_datos.py`: Creación del dataset y diccionario de variables.
    * `visualizacion_distribuciones.py`: Análisis exploratorio de los datos.
    * `analisis_muestral_tlc.py`: Simulación del Teorema del Límite Central ($\bar{x}$).
    * `estimacion_intervalos.py`: Cálculo de intervalos de confianza.
    * `prueba_hipotesis.py`: Test t-Student para comparación de medias ($\mu_1$ vs $\mu_2$).

## 📊 Resultados Principales

### 1. Teorema del Límite Central
Se demostró que, independientemente de la forma de la distribución poblacional, la distribución de las medias muestrales tiende a la normalidad conforme aumenta el número de simulaciones.

![Comparación TLC](reports/comparacion_tlc.png)

### 2. Prueba de Hipótesis
Se planteó una prueba de una sola cola:
* **$H_0: \mu_1 = \mu_2$** (No hay diferencia)
* **$H_1: \mu_1 > \mu_2$** (Activos duermen más)

**Resultado:** Con un p-valor extremadamente bajo ($< 0.05$), se rechaza la hipótesis nula, confirmando la influencia positiva del ejercicio en el descanso.

## 🛠️ Tecnologías y Requisitos
* **Lenguaje:** Python 3.x
* **Librerías:** `pandas`, `numpy`, `matplotlib`, `scipy`

## 🚀 Cómo ejecutar
1. Clona el repositorio: `git clone https://github.com/TU_USUARIO/HABITOS-SALUDABLES-INFERENCIA.git`
2. Instala las dependencias: `pip install pandas matplotlib scipy`
3. Ejecuta los scripts en la carpeta `src/` siguiendo el orden lógico.