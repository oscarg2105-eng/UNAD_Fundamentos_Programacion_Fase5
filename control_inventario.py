# Control de inventario y reabastecimiento de artículos
# Problema 3

# Inicialización de la matriz de inventario
inventario = [
    ["A001", "Resistencias", 15, 50],
    ["A002", "Condensadores", 30, 30],
    ["A003", "Diodos LED", 80, 50],
    ["A004", "Transistores", 0, 20],
    ["A005", "Circuitos integrados", 8, 25]
]


# Función para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Programa principal
print("CONTROL DE INVENTARIO")
print("-" * 50)

i = 0

while i < len(inventario):
    codigo = inventario[i][0]
    nombre = inventario[i][1]
    stock_actual = inventario[i][2]
    stock_minimo = inventario[i][3]

    cantidad_pedido = calcular_pedido(
        stock_actual, stock_minimo
    )

    print(f"Artículo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad_pedido}")
    print("-" * 50)

    i = i + 1
