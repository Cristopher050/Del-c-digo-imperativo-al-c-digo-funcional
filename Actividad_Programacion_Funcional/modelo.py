
from dataclasses import dataclass


@dataclass(frozen=True)
class Producto:
    codigo: int
    nombre: str
    categoria: str
    precio: float
    cantidad: int
