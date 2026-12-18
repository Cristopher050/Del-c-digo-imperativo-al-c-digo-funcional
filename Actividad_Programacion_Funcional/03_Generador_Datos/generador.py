
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from modelo import Producto


def generar_productos(cantidad, semilla=42):
    random.seed(semilla)

    nombres = [
        "Laptop", "Mouse", "Teclado", "Monitor",
        "Impresora", "Audifonos", "Tablet", "Celular",
        "Camara", "Parlante"
    ]

    categorias = [
        "Electronica", "Accesorios", "Computacion"
    ]

    productos = tuple(
        Producto(
            codigo=i + 1,
            nombre=random.choice(nombres),
            categoria=random.choice(categorias),
            precio=round(random.uniform(5, 1500), 2),
            cantidad=random.randint(0, 100)
        )
        for i in range(cantidad)
    )

    return productos


if __name__ == "__main__":
    datos = generar_productos(10)

    for producto in datos:
        print(producto)

    print("\nTotal de productos:", len(datos))
