# Matriz de inventario: [código, nombre, stock actual, stock mínimo]
inventario = [
    [101, "Cuadernos", 10, 15],
    [102, "Lápices", 40, 40],
    [103, "Borradores", 20, 25],
    [104, "Reglas", 12, 35],
    [105, "Compases", 30, 20],
    # >>> ZONA 1: agregar nuevo articulo nuevo
]

# Función: calcula la cantidad exacta a pedir de un artículo
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# >>> ZONA 2: aquí definir funcion nueva


# Ciclo: recorre cada artículo, calcula y muestra el resultado
print("=== REPORTE DE REABASTECIMIENTO ===")
total_a_reabastecer = 0

for fila in inventario:
    nombre = fila[1]
    actual = fila[2]
    minimo = fila[3]
    cantidad = calcular_cantidad_a_pedir(actual, minimo)
    print("Artículo:", nombre, "| Cantidad a pedir:", cantidad)
    if cantidad > 0:
        total_a_reabastecer = total_a_reabastecer + 1
    


# >>> ZONA 3: aquí

# Resumen final
print("Artículos que requieren reabastecimiento:", total_a_reabastecer)