
# ============================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Problema 2: Promociones de un restaurante
# Estudiante: Jose Orlando Ruiz
# ============================================================

# MATRIZ DEL MENU

menu = [
    ["Bandeja paisa", "Platos principales", 32000],
    ["Filete de pollo", "Platos principales", 28000],
    ["Lomo de res", "Platos principales", 42000],
    ["Hamburguesa clasica", "Comidas rapidas", 22000],
    ["Pizza personal", "Comidas rapidas", 24000],
    ["Ensalada cesar", "Ensaladas", 18000],
    ["Jugo natural", "Bebidas", 8000],
    ["Limonada de coco", "Bebidas", 12000]
]

# CONSTANTES

CATEGORIA_OBJETIVO = "Platos principales"
PORCENTAJE_DESCUENTO = 0.15
UMBRAL_PRECIO = 25000


# FUNCION DE CALCULO

def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:

        valor_descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - valor_descuento

    else:

        valor_descuento = 0
        precio_final = precio_base

    return precio_final, valor_descuento


# INFORME DEL RESTAURANTE

def mostrar_informe():

    print("\n")
    print("=" * 115)
    print("              RESTAURANTE - INFORME DE PROMOCIONES")
    print("=" * 115)

    print("Categoria promocional:", CATEGORIA_OBJETIVO)
    print("Descuento aplicado: 15%")
    print("Umbral de precio: $25.000")

    print("-" * 115)

    print(f"{'PRODUCTO':25} {'CATEGORIA':23} {'PRECIO BASE':18} "
          f"{'DESCUENTO':15} {'PRECIO FINAL':18}")

    print("-" * 115)

    productos_descuento = 0
    ahorro_total = 0

    for producto in menu:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, valor_descuento = calcular_precio_final(
            categoria, precio_base
        )

        print(
            f"{nombre:25} "
            f"{categoria:23} "
            f"${precio_base:15,.0f} "
            f"${valor_descuento:12,.0f} "
            f"${precio_final:15,.0f}"
        )

        if valor_descuento > 0:

            productos_descuento += 1
            ahorro_total += valor_descuento

    print("-" * 115)

    print("\nRESUMEN GENERAL")

    print("Total de productos:", len(menu))
    print("Productos con descuento:", productos_descuento)
    print(f"Ahorro total: ${ahorro_total:,.0f}")

    print("=" * 115)
    print("\nFIN DEL PROGRAMA")


# EJECUCION PRINCIPAL

if __name__ == "__main__":

    mostrar_informe()
