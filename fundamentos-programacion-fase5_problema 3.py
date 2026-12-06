"""
UNAD - Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA | Problema 3: Reabastecimiento de inventario
"""

# [código, nombre, stock_actual, stock_minimo]
inventario = [
    ["ART-001", "Resistencia 1 kOhm",   120, 200],
    ["ART-002", "Condensador 100 nF",   350, 300],
    ["ART-003", "Diodo 1N4007",          90, 150],
    ["ART-004", "Transistor 2N2222",     75,  75],
    ["ART-005", "Protoboard 830 pts",    12,  20],
    ["ART-006", "Cable Dupont M-M",       0,  50],
]


def cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuánto pedir solo si el stock actual está por debajo del mínimo."""
    return stock_minimo - stock_actual if stock_actual < stock_minimo else 0


def mostrar_reporte(matriz):
    """Recorre el inventario y muestra el informe de reabastecimiento."""
    print("=" * 54)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 54)
    print(f"{'Articulo':<24}{'Stock':>8}{'Minimo':>9}{'Pedir':>8}")
    print("-" * 54)

    total_pedir = 0
    items_reponer = 0

    for _, nombre, stock_actual, stock_minimo in matriz:
        pedido = cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<24}{stock_actual:>8}{stock_minimo:>9}{pedido:>8}")

        if pedido > 0:
            items_reponer += 1
            total_pedir += pedido

    print("-" * 54)
    print(f"Articulos a reponer: {items_reponer}")
    print(f"Total de unidades a pedir: {total_pedir}")


mostrar_reporte(inventario)