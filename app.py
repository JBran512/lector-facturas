import streamlit as st
from datetime import date
from extraer_datos import extraer_datos
from validar import validar_factura
from base_datos import guardar_factura

st.title("Lector de Facturas")

archivo_pdf = st.file_uploader("Sube tu factura en PDF", type=["pdf"])

if archivo_pdf is None:
    st.warning("Por favor, sube un archivo PDF para continuar.")
    st.stop()

if st.session_state.get("nombre_archivo") != archivo_pdf.name:
    with st.spinner("Procesando el PDF..."):
        extracted_data = extraer_datos(archivo_pdf)
        st.session_state["nombre_archivo"] = archivo_pdf.name
        st.session_state["factura"] = extracted_data

factura = st.session_state["factura"]

st.subheader("Detalles de la factura")
nit= st.text_input("NIT del emisor", value=factura['nit_emisor'])
serie = st.text_input("Serie", value=factura['serie'])
numero = st.text_input("Número", value=factura['numero'])
fecha = st.date_input("Fecha de emisión", value=date.fromisoformat(factura['fecha']))
st.subheader("Productos")
productos = st.data_editor(factura['productos'], num_rows="dynamic")
total = st.number_input("Total", value=factura['total'], format="%.2f")

factura_corregida = {
    "nit_emisor": nit,
    "serie": serie,
    "numero": numero,
    "fecha": fecha.strftime("%Y-%m-%d"),
    "productos": productos,
    "total": total
}

if st.button("Validar"):
    errores = validar_factura(factura_corregida)
    if errores:
        st.error("Errores encontrados en la factura:")
        for error in errores:
            st.write(f"- {error}")
    else:
        st.success("Factura válida.")

if st.button("Guardar"):
    errores = validar_factura(factura_corregida)
    if errores:
        st.error("No se puede guardar la factura debido a errores de validación:")
        for error in errores:
            st.write(f"- {error}")
        st.stop()
    factura_id = guardar_factura(factura_corregida)
    if factura_id is not None:
        st.success(f"Factura guardada exitosamente con ID: {factura_id}")
    else:
        st.error("Error al guardar la factura. Puede que ya exista en la base de datos.")