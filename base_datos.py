import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def conectar_bd():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def es_repetida(factura):
    with conectar_bd() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT COUNT(*) FROM facturas WHERE nit_emisor = %s AND serie = %s AND numero = %s",
                (factura['nit_emisor'], factura['serie'], factura['numero'])
            )
            return cur.fetchone()[0] > 0

def guardar_factura(factura):
    with conectar_bd() as conn:
        with conn.cursor() as cur:
            try:
                cur.execute(
                    "INSERT INTO facturas (nit_emisor, serie, numero, fecha, total) VALUES (%s, %s, %s, %s, %s) RETURNING id",
                    (factura['nit_emisor'], factura['serie'], factura['numero'], factura['fecha'], factura['total'])
                )
                factura_id = cur.fetchone()[0]

                for producto in factura['productos']:
                    cur.execute(
                        "INSERT INTO productos (factura_id, cantidad, descripcion, precio_unitario, subtotal) VALUES (%s, %s, %s, %s, %s)",
                        (factura_id, producto['cantidad'], producto['descripcion'], producto['precio_unitario'], producto['subtotal'])
                    )
            except psycopg.errors.UniqueViolation:
                return None

            return factura_id

if __name__ == "__main__":
    # Ejemplo de uso
    factura_ejemplo = {
        "nit_emisor": "1234567",
        "serie": "A",
        "numero": "001",
        "fecha": "2024-01-01",
        "productos": [
            {"cantidad": 2, "descripcion": "Producto 1", "precio_unitario": 10.0, "subtotal": 20.0},
            {"cantidad": 1, "descripcion": "Producto 2", "precio_unitario": 15.0, "subtotal": 15.0}
        ],
        "total": 35.0
    }

    if not es_repetida(factura_ejemplo):
        guardada = guardar_factura(factura_ejemplo)
        if guardada is not None:
            print(f"Factura {guardada} guardada exitosamente.")
        else:
            print("Error al guardar la factura.")
    else:
        print("La factura ya existe en la base de datos.")