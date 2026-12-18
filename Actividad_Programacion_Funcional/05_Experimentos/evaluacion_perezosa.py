
import sys
import time
import tracemalloc
import gc
import csv
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(CARPETA_PROYECTO))
sys.path.insert(0, str(CARPETA_PROYECTO / "02_Funcional"))
sys.path.insert(0, str(CARPETA_PROYECTO / "03_Generador_Datos"))

from generador import generar_productos
from funcional import (
    calcular_valor_producto,
    es_bajo_stock,
    esta_agotado,
    crear_filtro_categoria
)

CANTIDAD = 100000
REPETICIONES = 3


# ESTRATEGIA A: EVALUACION INMEDIATA
def procesamiento_inmediato(productos):

    valores = tuple(map(calcular_valor_producto, productos))
    bajos = tuple(filter(es_bajo_stock, productos))
    agotados = tuple(filter(esta_agotado, productos))

    electronica = tuple(
        filter(crear_filtro_categoria("Electronica"), productos)
    )
    accesorios = tuple(
        filter(crear_filtro_categoria("Accesorios"), productos)
    )
    computacion = tuple(
        filter(crear_filtro_categoria("Computacion"), productos)
    )

    return {
        "total_productos": len(productos),
        "total_unidades": sum(p.cantidad for p in productos),
        "valor_inventario": round(sum(valores), 2),
        "productos_bajo_stock": len(bajos),
        "productos_agotados": len(agotados),
        "valor_electronica": round(
            sum(map(calcular_valor_producto, electronica)), 2
        ),
        "valor_accesorios": round(
            sum(map(calcular_valor_producto, accesorios)), 2
        ),
        "valor_computacion": round(
            sum(map(calcular_valor_producto, computacion)), 2
        )
    }


# ESTRATEGIA B: EVALUACION PEREZOSA
def procesamiento_perezoso(productos):

    return {
        "total_productos": len(productos),
        "total_unidades": sum(p.cantidad for p in productos),
        "valor_inventario": round(
            sum(calcular_valor_producto(p) for p in productos), 2
        ),
        "productos_bajo_stock": sum(
            1 for p in productos if es_bajo_stock(p)
        ),
        "productos_agotados": sum(
            1 for p in productos if esta_agotado(p)
        ),
        "valor_electronica": round(
            sum(
                calcular_valor_producto(p)
                for p in productos
                if p.categoria == "Electronica"
            ), 2
        ),
        "valor_accesorios": round(
            sum(
                calcular_valor_producto(p)
                for p in productos
                if p.categoria == "Accesorios"
            ), 2
        ),
        "valor_computacion": round(
            sum(
                calcular_valor_producto(p)
                for p in productos
                if p.categoria == "Computacion"
            ), 2
        )
    }


# MEDICION DEL TIEMPO
def medir_tiempo(funcion, productos):
    tiempos = []

    for _ in range(REPETICIONES):
        inicio = time.perf_counter()
        resultado = funcion(productos)
        fin = time.perf_counter()

        tiempos.append(fin - inicio)

    return sum(tiempos) / len(tiempos)


# MEDICION DE MEMORIA
def medir_memoria(funcion, productos):
    gc.collect()
    tracemalloc.start()

    try:
        funcion(productos)
        memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    return memoria_pico / (1024 * 1024)


def ejecutar_experimento():

    print("===== EXPERIMENTO DE EVALUACION PEREZOSA =====")

    print(f"\nGenerando {CANTIDAD} productos...")
    productos = generar_productos(CANTIDAD)

    print("\nMidiendo evaluacion inmediata...")
    tiempo_inmediato = medir_tiempo(
        procesamiento_inmediato, productos
    )
    memoria_inmediata = medir_memoria(
        procesamiento_inmediato, productos
    )

    print("\nMidiendo evaluacion perezosa...")
    tiempo_perezoso = medir_tiempo(
        procesamiento_perezoso, productos
    )
    memoria_perezosa = medir_memoria(
        procesamiento_perezoso, productos
    )

    resultado_inmediato = procesamiento_inmediato(productos)
    resultado_perezoso = procesamiento_perezoso(productos)

    equivalentes = resultado_inmediato == resultado_perezoso

    print("\n===== RESULTADOS =====")
    print("Tiempo inmediato:", round(tiempo_inmediato, 5), "segundos")
    print("Tiempo perezoso:", round(tiempo_perezoso, 5), "segundos")

    print("Memoria inmediata:", round(memoria_inmediata, 3), "MB")
    print("Memoria perezosa:", round(memoria_perezosa, 3), "MB")

    print("\nResultados equivalentes:", equivalentes)

    carpeta = CARPETA_PROYECTO / "06_Resultados"
    carpeta.mkdir(exist_ok=True)

    archivo = carpeta / "Evaluacion_Perezosa.csv"

    with open(archivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)

        escritor.writerow([
            "Estrategia",
            "Tiempo_segundos",
            "Memoria_MB"
        ])

        escritor.writerow([
            "Inmediata",
            tiempo_inmediato,
            memoria_inmediata
        ])

        escritor.writerow([
            "Perezosa",
            tiempo_perezoso,
            memoria_perezosa
        ])

    print("\nArchivo guardado en:", archivo)

    if equivalentes:
        print("\nEXPERIMENTO FINALIZADO CORRECTAMENTE.")
    else:
        print("\nERROR: LOS RESULTADOS NO COINCIDEN.")


if __name__ == "__main__":
    ejecutar_experimento()
