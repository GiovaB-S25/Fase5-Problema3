
# Fase 5 - Evaluación Final POA
# Estudiante: Giovanny Gabriel Brito Sanchez
# Problema 3 - Reabastecimiento de inventario

# Matriz de inventario
inventario = [
    ["001", "Cuadernos", 5, 20],
    ["002", "Lapices", 30, 20],
    ["003", "Borradores", 8, 15],
    ["004", "Carpetas", 10, 10],
    ["005", "Marcadores", 3, 12]
]

# Funcion para calcular la cantidad a pedir
def calcular_cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados
print("REABASTECIMIENTO DE INVENTARIO")
print("--------------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_cantidad(stock_actual, stock_minimo)

    print(f"{nombre}: {cantidad} unidades a pedir")
