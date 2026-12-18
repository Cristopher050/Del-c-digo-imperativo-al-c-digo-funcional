
import sys
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(CARPETA_PROYECTO))
sys.path.insert(0, str(CARPETA_PROYECTO / "03_Generador_Datos"))

from generador import generar_productos


def procesar_inventario(productos):
    total_productos = 0
    total_unidades = 0
    valor_inventario = 0
    productos_bajo_stock = 0
    productos_agotados = 0

    valor_electronica = 0
    valor_accesorios = 0
    valor_computacion = 0

    for producto in productos:
        total_productos += 1

        precio_final = producto.precio

        if producto.categoria == "Electronica":
            precio_final *= 0.95

        valor_producto = precio_final * producto.cantidad

        total_unidades += producto.cantidad
        valor_inventario += valor_producto

        if producto.cantidad == 0:
            productos_agotados += 1
        elif producto.cantidad <= 5:
            productos_bajo_stock += 1

        if producto.categoria == "Electronica":
            valor_electronica += valor_producto
        elif producto.categoria == "Accesorios":
            valor_accesorios += valor_producto
        elif producto.categoria == "Computacion":
            valor_computacion += valor_producto

    return {
        "total_productos": total_productos,
        "total_unidades": total_unidades,
        "valor_inventario": round(valor_inventario, 2),
        "productos_bajo_stock": productos_bajo_stock,
        "productos_agotados": productos_agotados,
        "valor_electronica": round(valor_electronica, 2),
        "valor_accesorios": round(valor_accesorios, 2),
        "valor_computacion": round(valor_computacion, 2)
    }


if __name__ == "__main__":
    print("INICIANDO PROGRAMA IMPERATIVO...")

    productos = generar_productos(10)
    resultado = procesar_inventario(productos)

    print("\n===== REPORTE DE INVENTARIO IMPERATIVO =====")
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
