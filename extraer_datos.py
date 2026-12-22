import sys
import json 
import ollama
from pydantic import BaseModel
from leer_pdf import leer_pdf

class Producto(BaseModel):
    cantidad: float
    descripcion: str
    precio_unitario: float
    subtotal: float

class Factura(BaseModel):
    nit_emisor: str
    serie: str
    numero: str
    fecha: str
    productos: list[Producto]
    total: float

PROMPT_SISTEMA = """
Extrae los datos de esta factura y responde SOLO con un JSON, sin texto adicional.
Usa exactamente estos campos:
- nit_emisor (texto)
- serie (texto)
- numero (texto)
- fecha (formato AAAA-MM-DD)
- productos: lista con cantidad, descripcion, precio_unitario y subtotal (números, sin la Q)
- total (número, sin la Q)
No calcules ni corrijas nada, copia los valores tal como aparecen.
"""

def extraer_datos(ruta_pdf):
    texto_pdf = leer_pdf(ruta_pdf)

    respuesta = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": PROMPT_SISTEMA},
            {"role": "user", "content": texto_pdf}
        ],
        format = Factura.model_json_schema(),
        options = {"temperature": 0}
    )

    respuesta_texto = respuesta.message.content
    respuesta_json = Factura.model_validate_json(respuesta_texto).model_dump()
    return respuesta_json

if __name__ == "__main__":
    datos = extraer_datos(sys.argv[1])
    print(json.dumps(datos, indent=4, ensure_ascii=False))