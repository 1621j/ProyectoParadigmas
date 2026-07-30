from pathlib import Path

import streamlit as st


def cargar_estilos():
    """
    Carga los archivos CSS externos de la aplicación.
    """

    archivos_css = [
        Path("assets/css/base.css"),
        Path("assets/css/sidebar.css"),
        Path("assets/css/components.css")
    ]

    estilos = []

    for archivo in archivos_css:
        if archivo.exists():
            estilos.append(
                archivo.read_text(encoding="utf-8")
            )

    if estilos:
        st.markdown(
            f"<style>{''.join(estilos)}</style>",
            unsafe_allow_html=True
        )