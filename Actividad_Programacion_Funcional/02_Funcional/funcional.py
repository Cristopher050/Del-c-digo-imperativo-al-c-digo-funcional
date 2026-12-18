
import sys
from pathlib import Path
from functools import reduce

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CARPETA_PROYECTO))
sys.path.insert(0, str(CARPETA_PROYECTO / "03_Generador_Datos"))

from generador import generar_productos


# 1. FUNCIONES PURAS

def calcular_precio_final(producto):
    descuento = 0.05 if producto.categoria == "Electronica" else 0
    return producto.precio * (1 - descuento)


def calcular_valor_producto(producto):
    calcular_valor = componer(
        calcular_precio_final,
        lambda precio: precio * producto.cantidad
    )

    return calcular_valor(producto)

def es_bajo_stock(producto):
    return 0 < producto.cantidad <= 5


def esta_agotado(producto):
    return producto.cantidad == 0


# 2. CLOSURE: crea una función para filtrar por categoría

def crear_filtro_categoria(categoria):
    def filtro(producto):
        return producto.categoria == categoria
    return filtro


# 3. FUNCIÓN DE ORDEN SUPERIOR Y COMPOSICIÓN

def componer(funcion_a, funcion_b):
    return lambda dato: funcion_b(funcion_a(dato))


# 4. GENERADOR: procesamiento perezoso

def generar_valores(productos):
    for producto in productos:
        yield calcular_valor_producto(producto)


# 5. PROCESAMIENTO FUNCIONAL

def procesar_inventario_funcional(productos):

    # MAP: transforma los productos en sus valores
    valores = tuple(map(calcular_valor_producto, productos))

    # FILTER: selecciona productos con poco stock
    bajos_stock = tuple(filter(es_bajo_stock, productos))

    # FILTER: selecciona productos agotados
    agotados = tuple(filter(esta_agotado, productos))

    # REDUCE: suma el valor total del inventario
    valor_total = reduce(lambda a, b: a + b, valores, 0)

    # REDUCE: suma las unidades disponibles
    total_unidades = reduce(
        lambda acumulado, producto: acumulado + producto.cantidad,
        productos,
        0
    )

    # Closure para seleccionar cada categoría
    electronica = tuple(filter(crear_filtro_categoria("Electronica"), productos))
    accesorios = tuple(filter(crear_filtro_categoria("Accesorios"), productos))
    computacion = tuple(filter(crear_filtro_categoria("Computacion"), productos))

    # Reduce para calcular el valor por categoría
    valor_electronica = reduce(
        lambda a, p: a + calcular_valor_producto(p), electronica, 0
    )

    valor_accesorios = reduce(
        lambda a, p: a + calcular_valor_producto(p), accesorios, 0
    )

    valor_computacion = reduce(
        lambda a, p: a + calcular_valor_producto(p), computacion, 0
    )

    return {
        "total_productos": len(productos),
        "total_unidades": total_unidades,
        "valor_inventario": round(valor_total, 2),
        "productos_bajo_stock": len(bajos_stock),
        "productos_agotados": len(agotados),
        "valor_electronica": round(valor_electronica, 2),
        "valor_accesorios": round(valor_accesorios, 2),
        "valor_computacion": round(valor_computacion, 2)
    }


if __name__ == "__main__":

    print("INICIANDO PROGRAMA FUNCIONAL...")

    productos = generar_productos(10)

    resultado = procesar_inventario_funcional(productos)

    print("\n===== REPORTE DE INVENTARIO FUNCIONAL =====")
    print("Total de productos:", resultado["total_productos"])
    print("Total de unidades:", resultado["total_unidades"])
    print("Valor del inventario: $", resultado["valor_inventario"])
    print("Productos con bajo stock:", resultado["productos_bajo_stock"])
    print("Productos agotados:", resultado["productos_agotados"])

    print("\n===== VALOR POR CATEGORIA =====")
    print("Electronica: $", resultado["valor_electronica"])
    print("Accesorios: $", resultado["valor_accesorios"])
    print("Computacion: $", resultado["valor_computacion"])

    print("\nPROGRAMA FINALIZADO.")
