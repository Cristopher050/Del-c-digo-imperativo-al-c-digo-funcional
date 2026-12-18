# Actividad: Del código imperativo al código funcional

## 1. Descripción del proyecto

Este proyecto compara dos paradigmas de programación utilizando Python: programación imperativa y programación funcional.

La temática seleccionada es la **gestión de inventario**. El programa procesa productos, calcula el valor del inventario, identifica productos agotados y con bajo stock, y calcula los valores por categoría.

## 2. Requisitos

- Python 3.13 o compatible.
- Matplotlib para generar los gráficos.

## 3. Instalación

Instalar la dependencia con:

```bash
python -m pip install matplotlib
```

## 4. Estructura del proyecto

- `modelo.py`: estructura de los productos.
- `01_Imperativo/`: implementación imperativa.
- `02_Funcional/`: implementación funcional.
- `03_Generador_Datos/`: generación de datos sintéticos.
- `04_Pruebas/`: pruebas de equivalencia y casos especiales.
- `05_Experimentos/`: mediciones y experimentos.
- `06_Resultados/`: archivos CSV y gráficos.

## 5. Ejecución de los programas

Desde la carpeta principal:

### Generar datos

```bash
python .\03_Generador_Datos\generador.py
```

### Ejecutar versión imperativa

```bash
python .\01_Imperativo\imperativo.py
```

### Ejecutar versión funcional

```bash
python .\02_Funcional\funcional.py
```

### Ejecutar pruebas

```bash
python .\04_Pruebas\pruebas.py
```

### Ejecutar benchmark

```bash
python .\05_Experimentos\benchmark.py
```

### Generar gráficos

```bash
python .\05_Experimentos\graficar.py
```

### Ejecutar experimento de evaluación perezosa

```bash
python .\05_Experimentos\evaluacion_perezosa.py
```

## 6. Conceptos funcionales utilizados

La implementación funcional utiliza funciones puras, inmutabilidad, funciones de orden superior, `map`, `filter`, `reduce`, closures y generadores.

## 7. Resultados

Se realizaron pruebas de equivalencia entre ambas implementaciones y experimentos de rendimiento con diferentes cantidades de productos.

También se compararon la evaluación inmediata y la evaluación perezosa con 100.000 productos.

Los resultados medidos se encuentran en la carpeta `06_Resultados`.

## 8. Conclusión

El proyecto permitió comparar dos formas de resolver un mismo problema. Se comprobó la equivalencia de los resultados y se analizaron las diferencias de tiempo y consumo de memoria mediante experimentos ejecutados en el equipo utilizado.