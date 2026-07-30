import streamlit as st


def mostrar_estadisticas(tipos, estadisticas):
    """
    Muestra la clasificación de variables
    y las estadísticas descriptivas.
    """

    st.subheader("Detección automática de variables")

    st.dataframe(
        tipos,
        width="stretch"
    )

    st.subheader("Estadísticas descriptivas")

    if estadisticas.empty:
        st.warning(
            "El archivo no contiene columnas numéricas "
            "para calcular estadísticas descriptivas."
        )

    else:
        st.dataframe(
            estadisticas,
            width="stretch"
        )