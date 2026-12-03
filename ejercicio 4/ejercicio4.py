import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Cargar datos
df = pd.read_csv('resultados_hormigas.csv', skiprows=6)

# Renombrar columnas
columnas = df.columns.tolist()
df = df.rename(columns={
    columnas[2]: 'tasa_evaporacion',
    columnas[4]: 'comida_recolectada',
    columnas[5]: 'proporcion_A'
})

# 2. Agrupar datos por tasa de evaporación
resumen = df.groupby('tasa_evaporacion').agg(
    comida_media=('comida_recolectada', 'mean'),
    comida_std=('comida_recolectada', 'std'),
    prop_A_media=('proporcion_A', 'mean')
).reset_index()

# Calcular la proporción de B por descarte
resumen['prop_B_media'] = 100 - resumen['prop_A_media']

# 3. Gráfica 1: Tasa de evaporación vs Comida Recolectada
plt.figure(figsize=(10, 6))
plt.errorbar(resumen['tasa_evaporacion'], resumen['comida_media'], 
             yerr=resumen['comida_std'], fmt='-o', color='green', capsize=5)

plt.title('Impacto de la Evaporación en la Recolección Total')
plt.xlabel('Tasa de Evaporación')
plt.ylabel('Comida Promedio Recolectada (1000 ticks)')
plt.grid(True)
plt.xticks(resumen['tasa_evaporacion'])
plt.savefig('grafica_comida_hormigas.png')

# 4. Gráfica 2: Porcentaje de Explotación Fuente A vs B
plt.figure(figsize=(10, 6))
ancho = 0.015  # Ancho de las barras ajustado a la escala del eje X

plt.bar(resumen['tasa_evaporacion'] - ancho/2, resumen['prop_A_media'], 
        width=ancho, color='cyan', label='Fuente A (Cercana)')
plt.bar(resumen['tasa_evaporacion'] + ancho/2, resumen['prop_B_media'], 
        width=ancho, color='violet', label='Fuente B (Lejana)')

plt.title('Preferencia de Fuente según Tasa de Evaporación')
plt.xlabel('Tasa de Evaporación')
plt.ylabel('Porcentaje de Viajes (%)')
plt.legend()
plt.xticks(resumen['tasa_evaporacion'])
plt.grid(axis='y')
plt.savefig('grafica_fuentes_hormigas.png')

"""
Evaporación óptima: Según la primera gráfica, ¿qué tasa_evaporacion maximiza la recolección 
y por qué fallan tanto los valores extremos muy bajos (0.01) como los muy altos (0.50)?
Respuesta: Se maximiza con una tasa moderada (entre 0.05 y 0.10). Falla en 0.01 porque los 
rastros obsoletos nunca desaparecen (confundiendo a las hormigas), y en 0.50 porque la feromona 
se evapora demasiado rápido antes de que otras compañeras puedan seguir el rastro.   


Emergencia del camino más corto: A partir de la segunda gráfica, explique cómo logra la colonia 
priorizar la Fuente A sobre la B si ninguna hormiga conoce las coordenadas de las fuentes.
Respuesta: Al estar más cerca, los viajes a la Fuente A toman menos tiempo. Esto provoca que se 
deposite feromona con mayor frecuencia en esa ruta, atrayendo a más exploradoras y creando un 
ciclo automático que consolida el camino más corto (estigmergia).
"""