CREATE TABLE IF NOT EXISTS facturas(
    id SERIAL PRIMARY KEY,
    nit_emisor VARCHAR(20) NOT NULL,
    serie VARCHAR(30) NOT NULL,
    numero VARCHAR(20) NOT NULL,
    fecha DATE NOT NULL,
    total NUMERIC(10, 2) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(nit_emisor, serie, numero)
);

CREATE TABLE IF NOT EXISTS productos(
    id SERIAL PRIMARY KEY,
    factura_id INT NOT NULL REFERENCES facturas(id) ON DELETE CASCADE,
    cantidad NUMERIC(10, 2) NOT NULL,
    descripcion VARCHAR(255) NOT NULL,
    precio_unitario NUMERIC(10, 2) NOT NULL,
    subtotal NUMERIC(10, 2) NOT NULL
);