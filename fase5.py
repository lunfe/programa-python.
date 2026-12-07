# Fase 5 - Evaluación Final POA
# Problema 3: Inventario

# Matriz: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Arroz", 10, 25],
    ["A002", "Aceite", 30, 20],
    ["A003", "Azúcar", 5, 15],
    ["A004", "Sal", 12, 12],
    ["A005", "Café", 8, 20],
]

def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("INFORME DE REABASTECIMIENTO")
print("-" * 35)
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad} unidades")