# SISTEMA DE CONTROL DE INVENTARIO

# Matriz con los datos de los articulos
inventario = [
    [101, "Teclado", 5, 15],
    [102, "Mouse", 20, 10],
    [103, "Monitor", 3, 8],
    [104, "Audifonos", 4, 12],
    [105, "Memoria USB", 25, 10]
]


# Funcion para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Programa principal
print("====================================")
print("     SISTEMA DE CONTROL DE INVENTARIO")
print("====================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

print("------------------------------------")
print("Proceso finalizado.")