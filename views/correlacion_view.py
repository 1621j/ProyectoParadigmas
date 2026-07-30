import streamlit as st

from modules.graphics import (
    generar_heatmap,
    generar_scatter,
    obtener_columnas_numericas
)


def mostrar_correlacion(df):
    """
    Muestra el mapa de correlación y permite seleccionar
    las variables para el gráfico de dispersión.
    """

    columnas_numericas = obtener_columnas_numericas(df)

    st.subheader("Mapa de correlación")

    if len(columnas_numericas) < 2:
        st.warning(
            "Se necesitan al menos dos columnas numéricas "
            "para calcular correlaciones."
        )
        return

    with st.spinner(
        "Calculando correlaciones..."
    ):
        heatmap = generar_heatmap(df)

    if heatmap is not None:
        st.plotly_chart(
            heatmap,
            width="stretch",
            key="mapa_correlacion"
        )

    st.subheader("Relación entre variables")

    columna1, columna2 = st.columns(2)

    columna_x = columna1.selectbox(
        "Variable del eje X",
        columnas_numericas,
        index=0,
        key="scatter_x"
    )

    indice_y = (
        1 if len(columnas_numericas) > 1 else 0
    )

    columna_y = columna2.selectbox(
        "Variable del eje Y",
        columnas_numericas,
        index=indice_y,
        key="scatter_y"
    )

    figura = generar_scatter(
        df,
        columna_x,
        columna_y
    )

    if figura is not None:
        st.plotly_chart(
            figura,
            width="stretch",
            key="grafico_dispersion"
        )