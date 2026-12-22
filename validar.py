import sys
from extraer_datos import extraer_datos
from base_datos import es_repetida

MARGEN = 0.01

def son_iguales(a, b):
    return abs(a - b) < MARGEN

def validar_productos(productos):
    errores = []
    for i, producto in enumerate(productos):
        cantidad = producto['cantidad']
        precio_unitario = producto['precio_unitario']
        subtotal = producto['subtotal']

        if not son_iguales(cantidad * precio_unitario, subtotal):
            errores.append(f"Producto {i + 1}: Subtotal incorrecto. "
                           f"Esperado: Q{cantidad * precio_unitario:.2f}, "
                           f"Encontrado: Q{subtotal:.2f}")
    return errores

def validar_total(total, productos):
    errores = []
    suma_subtotales = sum(producto['subtotal'] for producto in productos)
    if not son_iguales(suma_subtotales, total):
        errores.append(f"Los productos suman Q{suma_subtotales:.2f}, pero el total es Q{total:.2f}.")
    return errores


def validar_que_tiene_productos(factura):
    if not factura['productos']:
        return ["La factura no tiene productos."]
    return []

def validar_factura(factura):
    errores = []

    if es_repetida(factura):
        errores.append("Factura repetida.")

    errores += validar_productos(factura['productos'])
    errores += validar_total(factura['total'], factura['productos'])
    errores += validar_que_tiene_productos(factura)

    return errores

if __name__ == "__main__":
    ruta_pdf = sys.argv[1]
    factura = extraer_datos(ruta_pdf)

    errores = validar_factura(factura)

    if errores:
        print("Errores encontrados:")
        for error in errores:
            print(f"- {error}")
    else:
        print("Factura válida.")