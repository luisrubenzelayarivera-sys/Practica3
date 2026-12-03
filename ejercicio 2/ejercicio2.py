import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar y limpiar datos
df = pd.read_csv('resultados_trafico.csv', skiprows=6)

# Renombrar columnas asumiendo el formato estándar de NetLogo Table
columnas = df.columns.tolist()
df = df.rename(columns={
    columnas[1]: 'num_coches',
    columnas[2]: 'p_frenado',
    columnas[4]: 'velocidad_promedio',
    columnas[5]: 'flujo_vehicular'
})

# La densidad en este modelo (100 celdas) es exactamente num_coches / 100
df['densidad'] = df['num_coches'] / 100.0

# 2. Agrupar datos por p_frenado y densidad
resumen = df.groupby(['p_frenado', 'densidad']).agg(
    vel_media=('velocidad_promedio', 'mean'),
    vel_std=('velocidad_promedio', 'std'),
    flujo_medio=('flujo_vehicular', 'mean'),
    flujo_std=('flujo_vehicular', 'std')
).reset_index()

# Separar en dos DataFrames para facilitar el graficado
df_ideal = resumen[resumen['p_frenado'] == 0.0]
df_real = resumen[resumen['p_frenado'] == 0.3]

# 3. Gráfica 1: Densidad vs Velocidad Promedio (Diagrama Fundamental)
plt.figure(figsize=(10, 6))
plt.errorbar(df_ideal['densidad'], df_ideal['vel_media'], yerr=df_ideal['vel_std'], 
             fmt='-o', color='blue', label='Conductores Ideales (p=0.0)', capsize=5)
plt.errorbar(df_real['densidad'], df_real['vel_media'], yerr=df_real['vel_std'], 
             fmt='-s', color='red', label='Conductores Reales (p=0.3)', capsize=5)

plt.title('Diagrama Fundamental: Densidad vs Velocidad Promedio')
plt.xlabel('Densidad Vehicular (Coches / Celdas)')
plt.ylabel('Velocidad Promedio')
plt.legend()
plt.grid(True)
plt.savefig('grafica_velocidad_trafico.png')
# plt.show() # Descomentado si no estás en un entorno virtual sin interfaz gráfica

# 4. Gráfica 2: Densidad vs Flujo Vehicular Promedio
plt.figure(figsize=(10, 6))
plt.plot(df_ideal['densidad'], df_ideal['flujo_medio'], '-o', color='blue', label='Conductores Ideales (p=0.0)')
plt.plot(df_real['densidad'], df_real['flujo_medio'], '-s', color='red', label='Conductores Reales (p=0.3)')

plt.title('Diagrama Fundamental: Densidad vs Flujo Vehicular')
plt.xlabel('Densidad Vehicular (Coches / Celdas)')
plt.ylabel('Flujo Vehicular Promedio')
plt.legend()
plt.grid(True)
plt.savefig('grafica_flujo_trafico.png')
# plt.show()

"""
1. Capacidad critica:
El flujo maximo ideal se alcanza en una densidad del 16.6% (unos 16 a 17 coches). 
Esto responde a la formula teorica 1 / (velocidad_maxima + 1), que con una velocidad 
de 5 equivale a 1/6. Superar esa cantidad provoca el colapso del trafico.

2. Impacto humano:
La aleatoriedad (p_frenado = 0.3) reduce drasticamente el flujo maximo (el colapso 
ocurre a densidades mucho menores) y aumenta la variabilidad (barras de error mas grandes). 
Las frenadas imprevistas causan un "efecto acordeon" que genera atascos fantasma rapidamente.
"""