import sys
import pdfplumber

def leer_pdf(ruta_pdf):
    with pdfplumber.open(ruta_pdf) as pdf:
        return "\n".join(p.extract_text() or "" for p in pdf.pages)

if __name__ == "__main__":
    print(leer_pdf(sys.argv[1]))