
import csv
from pathlib import Path
import matplotlib.pyplot as plt

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

archivo_csv = CARPETA_PROYECTO / "06_Resultados" / "Mediciones.csv"
carpeta_graficos = CARPETA_PROYECTO / "06_Resultados" / "Graficos"

carpeta_graficos.mkdir(parents=True, exist_ok=True)

cantidades = []
tiempos_imp = []
tiempos_fun = []
memorias_imp = []
memorias_fun = []

with open(archivo_csv, "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)

    for fila in lector:
        cantidades.append(int(fila["Cantidad"]))
        tiempos_imp.append(float(fila["Tiempo_Imperativo"]))
        tiempos_fun.append(float(fila["Tiempo_Funcional"]))
        memorias_imp.append(float(fila["Memoria_Imperativa_MB"]))
        memorias_fun.append(float(fila["Memoria_Funcional_MB"]))


# GRAFICO 1: TIEMPO DE EJECUCION

plt.figure(figsize=(10, 6))

plt.plot(cantidades, tiempos_imp, marker="o", label="Imperativo")
plt.plot(cantidades, tiempos_fun, marker="o", label="Funcional")

plt.xscale("log")
plt.xlabel("Cantidad de productos")
plt.ylabel("Tiempo en segundos")
plt.title("Comparacion del tiempo de ejecucion")
plt.legend()
plt.grid(True)

plt.savefig(carpeta_graficos / "comparacion_tiempo.png")
plt.close()


# GRAFICO 2: CONSUMO DE MEMORIA

plt.figure(figsize=(10, 6))

plt.plot(cantidades, memorias_imp, marker="o", label="Imperativo")
plt.plot(cantidades, memorias_fun, marker="o", label="Funcional")

plt.xscale("log")
plt.xlabel("Cantidad de productos")
plt.ylabel("Memoria utilizada (MB)")
plt.title("Comparacion del consumo de memoria")
plt.legend()
plt.grid(True)

plt.savefig(carpeta_graficos / "comparacion_memoria.png")
plt.close()

print("GRAFICOS GENERADOS CORRECTAMENTE.")
print("Ubicacion:", carpeta_graficos)
