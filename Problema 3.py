def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades pedir según el stock actual y el mínimo requerido."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte_inventario(inventario):
    """Recorre la matriz de inventario y muestra qué artículos requieren pedido."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} (Código: {codigo}) | Cantidad a pedir: {cantidad_pedir}")


def main():
    # Formato por fila: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Cuaderno Argollado", 8, 15],
        ["ART-02", "Bolígrafo Negro", 45, 30],
        ["ART-03", "Resma Papel Carta", 12, 12],
        ["ART-04", "Marcador Permanente", 4, 10],
        ["ART-05", "Tijeras Escolares", 20, 10],
    ]

    mostrar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()