
import sys
import time
import tracemalloc
import csv
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(CARPETA_PROYECTO))
sys.path.insert(0, str(CARPETA_PROYECTO / "01_Imperativo"))
sys.path.insert(0, str(CARPETA_PROYECTO / "02_Funcional"))
sys.path.insert(0, str(CARPETA_PROYECTO / "03_Generador_Datos"))

from imperativo import procesar_inventario
from funcional import procesar_inventario_funcional
from generador import generar_productos


CANTIDADES = [100, 1000, 10000, 100000, 1000000]
REPETICIONES = 3


def medir_tiempo(funcion, productos):
    tiempos = []

    for _ in range(REPETICIONES):
        inicio = time.perf_counter()
        funcion(productos)
        fin = time.perf_counter()

        tiempos.append(fin - inicio)

    return sum(tiempos) / len(tiempos)


def medir_memoria(funcion, productos):
    tracemalloc.start()

    funcion(productos)

    memoria_actual, memoria_pico = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return memoria_pico / (1024 * 1024)


def ejecutar_benchmark():
    carpeta_resultados = CARPETA_PROYECTO / "06_Resultados"
    carpeta_resultados.mkdir(exist_ok=True)

    archivo_csv = carpeta_resultados / "Mediciones.csv"

    with open(archivo_csv, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow([
            "Cantidad",
            "Tiempo_Imperativo",
            "Tiempo_Funcional",
            "Memoria_Imperativa_MB",
            "Memoria_Funcional_MB"
        ])

        for cantidad in CANTIDADES:
            print(f"\nMidiendo {cantidad} productos...")

            productos = generar_productos(cantidad)

            tiempo_imp = medir_tiempo(
                procesar_inventario, productos
            )

            tiempo_fun = medir_tiempo(
                procesar_inventario_funcional, productos
            )

            memoria_imp = medir_memoria(
                procesar_inventario, productos
            )

            memoria_fun = medir_memoria(
                procesar_inventario_funcional, productos
            )

            escritor.writerow([
                cantidad,
                tiempo_imp,
                tiempo_fun,
                memoria_imp,
                memoria_fun
            ])

            print("Imperativo:", round(tiempo_imp, 5), "segundos")
            print("Funcional:", round(tiempo_fun, 5), "segundos")
            print("Memoria imperativa:", round(memoria_imp, 3), "MB")
            print("Memoria funcional:", round(memoria_fun, 3), "MB")

    print("\nBENCHMARK FINALIZADO.")
    print("Archivo guardado en:", archivo_csv)


if __name__ == "__main__":
    ejecutar_benchmark()
