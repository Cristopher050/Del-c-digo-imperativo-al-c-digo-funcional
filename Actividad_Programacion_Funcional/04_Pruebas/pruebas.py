
import sys
from pathlib import Path

CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(CARPETA_PROYECTO))
sys.path.insert(0, str(CARPETA_PROYECTO / "01_Imperativo"))
sys.path.insert(0, str(CARPETA_PROYECTO / "02_Funcional"))

from modelo import Producto
from imperativo import procesar_inventario
from funcional import procesar_inventario_funcional


def probar(nombre, productos, esperado=None):
    original = tuple(productos)

    resultado_imperativo = procesar_inventario(original)
    resultado_funcional = procesar_inventario_funcional(original)

    correcto = resultado_imperativo == resultado_funcional

    if esperado is not None:
        correcto = correcto and resultado_funcional == esperado

    correcto = correcto and original == tuple(productos)

    if correcto:
        print(f"PRUEBA SUPERADA: {nombre}")
    else:
        print(f"PRUEBA FALLIDA: {nombre}")
        print("Imperativo:", resultado_imperativo)
        print("Funcional:", resultado_funcional)


def ejecutar_pruebas():
    print("===== PRUEBAS DE CASOS ESPECIALES =====\n")

    # 1. Inventario vacío
    probar("Inventario vacío", ())

    # 2. Un producto electrónico con descuento del 5 %
    probar(
        "Un producto electrónico",
        (Producto(1, "Laptop", "Electronica", 100, 5),),
        {
            "total_productos": 1,
            "total_unidades": 5,
            "valor_inventario": 475.0,
            "productos_bajo_stock": 1,
            "productos_agotados": 0,
            "valor_electronica": 475.0,
            "valor_accesorios": 0,
            "valor_computacion": 0
        }
    )

    # 3. Producto agotado
    probar(
        "Producto agotado",
        (Producto(2, "Mouse", "Accesorios", 20, 0),)
    )

    # 4. Producto con cantidad superior a 5
    probar(
        "Producto con stock normal",
        (Producto(3, "Teclado", "Computacion", 30, 6),)
    )

    # 5. Varias categorías
    probar(
        "Productos de diferentes categorías",
        (
            Producto(4, "Laptop", "Electronica", 1000, 2),
            Producto(5, "Mouse", "Accesorios", 20, 10),
            Producto(6, "Monitor", "Computacion", 200, 3)
        )
    )

    print("\n===== TODAS LAS PRUEBAS HAN FINALIZADO =====")


if __name__ == "__main__":
    ejecutar_pruebas()
