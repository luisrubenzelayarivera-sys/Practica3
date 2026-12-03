import pandas as pd
import matplotlib.pyplot as plt

# 1. Cargar y limpiar datos
df = pd.read_csv('resultados_boids.csv', skiprows=6)

# Renombrar columnas asumiendo el orden del BehaviorSpace
columnas = df.columns.tolist()
df = df.rename(columns={
    columnas[3]: 'peso_alineacion',
    columnas[5]: 'polarizacion',
    columnas[6]: 'vecinos_promedio'
})

# 2. Agrupar datos por peso de alineación
resumen = df.groupby('peso_alineacion').agg(
    pol_media=('polarizacion', 'mean'),
    pol_std=('polarizacion', 'std'),
    vecinos_media=('vecinos_promedio', 'mean'),
    vecinos_std=('vecinos_promedio', 'std')
).reset_index()

# 3. Gráfica 1: Alineación vs Polarización (Transición de Fase)
plt.figure(figsize=(10, 6))
plt.errorbar(resumen['peso_alineacion'], resumen['pol_media'], yerr=resumen['pol_std'], 
             fmt='-o', color='blue', capsize=5)

plt.title('Transición Orden-Desorden en la Bandada')
plt.xlabel('Peso de Alineación')
plt.ylabel('Polarización Promedio')
plt.axhline(y=0.85, color='r', linestyle='--', label='Umbral Sincronización (0.85)')
plt.legend()
plt.grid(True)
plt.savefig('grafica_polarizacion_boids.png')

# 4. Gráfica 2: Alineación vs Vecinos Promedio
plt.figure(figsize=(10, 6))
plt.errorbar(resumen['peso_alineacion'], resumen['vecinos_media'], yerr=resumen['vecinos_std'], 
             fmt='-s', color='green', capsize=5)

plt.title('Agrupamiento: Alineación vs Vecinos Promedio')
plt.xlabel('Peso de Alineación')
plt.ylabel('Vecinos Promedio en Radio de Visión')
plt.grid(True)
plt.savefig('grafica_vecinos_boids.png')

"""
1.	Transición de fase (Orden-Desorden): Según la primera gráfica, ¿a partir de qué valor de 
peso_alineacion el sistema pasa de un movimiento caótico a una bandada sincronizada 
(polarizacion > 0.85)?

El sistema pasa del caos a una bandada completamente sincronizada (polarización > 0.85) 
generalmente a partir de un peso_alineacion cercano a 0.6 o 1.0. En valores menores, la 
regla de alineación es demasiado débil para vencer la perturbación aleatoria y las correcciones 
de cohesión/separación.

2.	Tensión entre reglas: ¿Qué patrón espacial emerge cuando peso_cohesion y peso_separacion 
son altos pero peso_alineacion = 0.0 (ej. remolinos o milling) y cómo se refleja en ambas métricas?

Cuando alineación es 0.0, pero cohesión y separación son altos, emerge un patrón de "remolinos". 
Los agentes se agrupan en una bola (alta cohesión) y giran continuamente esquivándose 
(alta separación) sin ponerse de acuerdo hacia dónde ir. En las métricas, esto se refleja en una 
polarización baja (cercana a 0) pero unos vecinos_promedio altísimos al estar fuertemente 
aglomerados.
"""