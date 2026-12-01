# Grupo_Fase5_Johan_Velasquez
Codigo python ejercicio 3 fase 5
# Inventario de una tienda tecnológica

inventario = [
    ["T101", "Teclado Gamer", 8, 15],
    ["T102", "Mouse Inalambrico", 20, 10],
    ["T103", "Monitor 24 pulgadas", 4, 8],
    ["T104", "Memoria USB 64GB", 30, 25],
    ["T105", "Audifonos Bluetooth", 2, 12]
]

# Función que calcula la cantidad exacta a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("===== REPORTE DE REABASTECIMIENTO =====\n")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo)

    print(f"Artículo: {nombre}")
    print(f"Código: {codigo}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
    print("-" * 40)
