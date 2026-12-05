# Matriz de inventario: [código, nombre, stock actual, stock mínimo]
inventario = [
    [101, "Cuadernos", 10, 15],
    [102, "Lápices", 40, 40],
    [103, "Borradores", 20, 25],
    [104, "Reglas", 12, 35],
    [105, "Compases", 30, 20],
    [106,"marcadores",6,7]
]

# Función: calcula la cantidad exacta a pedir de un artículo
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

totalAReabastecer = 0
# Ciclo: recorre cada artículo, calcula y muestra el resultado
print("=== REPORTE DE REABASTECIMIENTO ===")


for fila in inventario:
    nombre = fila[1]
    actual = fila[2]
    minimo = fila[3]
    cantidad = calcular_cantidad_a_pedir(actual, minimo)
    print("Artículo:", nombre, "| Cantidad a pedir:", cantidad)
    if cantidad >0:
        totalAReabastecer = totalAReabastecer + 1
        
print(f"la cantidad de articulos a reabastecer son: {totalAReabastecer}")