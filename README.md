# 📄 Lector de facturas con IA

Aplicación que lee facturas en PDF, extrae sus datos con un modelo de IA local (Ollama), valida que los montos cuadren y que la factura no esté repetida, y la guarda en PostgreSQL. Incluye una página web para subir, corregir y guardar facturas.

## 🎬 Demo

<!-- Arrastra aquí el video comprimido (menos de 10 MB) desde el editor de GitHub -->

En la demo se sube una factura cuyo total no cuadra con sus productos. La validación detecta el error, el usuario lo corrige en la página y la factura se guarda. Al intentar guardarla otra vez, se rechaza por estar repetida.

## ⚙️ Cómo funciona

```
PDF ──► pdfplumber ──► texto ──► Ollama (qwen2.5:7b) ──► JSON validado con Pydantic
                                                              │
                         PostgreSQL ◄── guardar ◄── validar ◄─┘
                                                      ▲
                                    página en Streamlit (subir · corregir · guardar)
```

1. **Lectura:** `pdfplumber` extrae el texto del PDF.
2. **Extracción con IA:** el texto se envía a un modelo local con Ollama. La respuesta se fuerza a un esquema JSON (*structured outputs*) definido con Pydantic: NIT emisor, serie, número, fecha, productos y total. El modelo tiene instrucciones de copiar los valores sin corregirlos, para que la validación pueda detectar errores reales.
3. **Validación:**
   - Cada producto: `cantidad × precio_unitario = subtotal`.
   - La suma de los subtotales es igual al total.
   - La factura tiene al menos un producto.
   - La factura no existe ya en la base de datos (NIT emisor + serie + número).
4. **Guardado:** se insertan la factura y sus productos en una sola transacción. La restricción `UNIQUE` de PostgreSQL rechaza las repetidas aunque dos usuarios guarden al mismo tiempo.
5. **Página web:** en Streamlit el usuario sube el PDF, revisa y corrige los datos extraídos, valida y guarda.

## 🛠️ Tecnologías

- **Python 3.13**
- **pdfplumber**: lectura de PDF
- **Ollama** con **qwen2.5:7b**: IA local, gratis y sin enviar datos a terceros
- **Pydantic**: esquema y validación del JSON
- **PostgreSQL 17** + **psycopg 3**: base de datos
- **Streamlit**: página web

## 🚀 Instalación

**Requisitos:** Python 3.11 o superior, [PostgreSQL](https://www.postgresql.org/download/) y [Ollama](https://ollama.com). Para el modelo de 7B se recomiendan al menos 8 GB de RAM.

1. Clona el repositorio y crea un entorno virtual:
   ```bash
   git clone https://github.com/TU_USUARIO/lector-facturas.git
   cd lector-facturas
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # Linux / macOS
   pip install -r requirements.txt
   ```

2. Descarga el modelo de IA:
   ```bash
   ollama pull qwen2.5:7b
   ```

3. Crea la base de datos y las tablas:
   ```bash
   psql -U postgres -c "CREATE DATABASE facturas;"
   psql -U postgres -d facturas -f esquema.sql
   ```

4. Configura la conexión: copia `.env.example` como `.env` y pon tu contraseña de PostgreSQL.

5. Inicia la aplicación:
   ```bash
   streamlit run app.py
   ```
   Se abre en `http://localhost:8501`.

## 📁 Estructura

| Archivo | Qué hace |
|---|---|
| `leer_pdf.py` | Extrae el texto de un PDF |
| `extraer_datos.py` | Envía el texto a Ollama y devuelve los datos como diccionario validado con Pydantic |
| `validar.py` | Revisa subtotales, total, productos y facturas repetidas |
| `base_datos.py` | Conexión a PostgreSQL, búsqueda de repetidas y guardado de facturas |
| `esquema.sql` | Tablas `facturas` y `productos` |
| `app.py` | Página en Streamlit para subir, corregir y guardar |
| `factura_*.pdf` | Facturas de ejemplo para probar |

También puedes usar cada paso desde la terminal:
```bash
python leer_pdf.py factura_1.pdf
python extraer_datos.py factura_1.pdf
python validar.py factura_3_con_error.pdf
```

## 🧾 Facturas de ejemplo

Las facturas incluidas son **ficticias** y no tienen validez fiscal. `factura_3_con_error.pdf` tiene un total que no cuadra a propósito (los productos suman Q413.00, pero el total dice Q513.00), para probar la validación.

## 🔮 Mejoras futuras

- Demo en línea con una API en la nube (Gemini o Groq) en lugar de Ollama local.
- Manejo de filas vacías al agregar productos en la tabla.
- OCR para facturas escaneadas o fotografiadas.
- Lista de facturas guardadas dentro de la página.
