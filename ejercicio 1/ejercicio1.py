import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar y limpiar datos
# NetLogo exporta un encabezado de texto de 6 líneas en formato Table. Lo saltamos.
df = pd.read_csv('resultados_schelling.csv', skiprows=6)

# Renombrar las columnas para facilitar su uso (NetLogo incluye corchetes en los nombres originales)
# El orden por defecto en NetLogo Table es: run, umbral_similitud, step, %_similitud_real, %_felices
columnas = df.columns.tolist()
df = df.rename(columns={
    columnas[1]: 'umbral_similitud',
    columnas[2]: 'ticks',
    columnas[3]: 'similitud_real',
    columnas[4]: 'porcentaje_felices'
})

# 2. Procesamiento: Agrupar por umbral y calcular media/desviación estándar
resumen = df.groupby('umbral_similitud').agg(
    similitud_media=('similitud_real', 'mean'),
    similitud_std=('similitud_real', 'std'),
    ticks_media=('ticks', 'mean'),
    ticks_std=('ticks', 'std')
).reset_index()

print("Resultados agrupados:")
print(resumen)

# 3. Gráfica 1: Umbral vs Similitud Real
plt.figure(figsize=(10, 6))
plt.errorbar(resumen['umbral_similitud'], resumen['similitud_media'], 
             yerr=resumen['similitud_std'], fmt='-o', color='blue', 
             capsize=5, label='Similitud Real (Media)')

# Recta de referencia y=x
plt.plot([10, 80], [10, 80], 'r--', label='y = x (Umbral = Similitud)')

plt.title('Segregación: Tolerancia Individual vs Similitud Real')
plt.xlabel('Umbral de Similitud Requerido (%)')
plt.ylabel('Similitud Real Alcanzada (%)')
plt.legend()
plt.grid(True)
plt.savefig('grafica_similitud.png')
plt.show()

# 4. Gráfica 2: Umbral vs Ticks de Convergencia
plt.figure(figsize=(10, 6))
plt.errorbar(resumen['umbral_similitud'], resumen['ticks_media'], 
             yerr=resumen['ticks_std'], fmt='-s', color='orange', capsize=5)

plt.title('Esfuerzo de Convergencia del Sistema')
plt.xlabel('Umbral de Similitud Requerido (%)')
plt.ylabel('Ticks Promedio para Converger')
plt.grid(True)
plt.savefig('grafica_ticks.png')
plt.show()

"""
1. Con un umbral del 30%, ¿qué porcentaje de similitud real se alcanza en promedio 
y por qué difiere tanto?
Se alcanza entre 70% y 80% de similitud real. Difiere porque ocurre un efecto dominó: 
la mudanza de un solo agente altera la satisfacción de sus viejos y nuevos vecinos, 
provocando más mudanzas en cadena hasta formar grandes bloques segregados que superan 
con creces la pequeña preferencia individual.  
2. Según la segunda gráfica, ¿en qué valor de umbral el sistema colapsa?
El colapso ocurre generalmente a partir del umbral del 70% al 80%. Al ser tan exigentes, 
los agentes rara vez encuentran una celda vacía que los satisfaga, atrapando al sistema 
en un ciclo infinito de mudanzas que agota el límite de los 500 ticks.
"""