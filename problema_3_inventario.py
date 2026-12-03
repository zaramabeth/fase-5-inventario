"""Fundamentos de Programación. Fase 5, problema 3."""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades que faltan para alcanzar el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene código, nombre, stock actual y stock mínimo.
    inventario = [
        ["A01", "Panes", 6, 10],
        ["A02", "Chorizos", 10, 10],
        ["A03", "Porciones de papas", 12, 10],
        ["A04", "Empanadas", 0, 8],
        ["A05", "Hamburguesas", 4, 6],
    ]

    print("INFORME DE REABASTECIMIENTO")
    print(f"{'Artículo':<24} {'Unidades a pedir':>16}")
    for codigo, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<24} {cantidad:>16}")


if __name__ == "__main__":
    main()
