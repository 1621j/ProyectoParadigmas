import streamlit as st

from modules.graphics import (
    generar_barras,
    generar_boxplot,
    generar_histograma,
    obtener_columnas_categoricas,
    obtener_columnas_numericas
)


def mostrar_histograma(df):
    """
    Permite seleccionar una variable numérica
    y genera únicamente su histograma.
    """

    st.subheader("▧ Histograma")

    st.caption(
        "Analiza la distribución y frecuencia "
        "de una variable numérica."
    )

    columnas = obtener_columnas_numericas(df)

    if not columnas:
        st.warning(
            "El archivo no contiene columnas numéricas."
        )
        return

    columna = st.selectbox(
        "Selecciona una variable numérica",
        columnas,
        key="histograma_variable"
    )

    with st.spinner("Generando histograma..."):
        figura = generar_histograma(
            df,
            columna
        )

    st.plotly_chart(
        figura,
        width="stretch",
        key=f"histograma_{columna}"
    )


def mostrar_boxplot(df):
    """
    Permite seleccionar una variable numérica
    y genera únicamente su diagrama de caja.
    """

    st.subheader("▢ Diagrama de caja")

    st.caption(
        "Permite observar la dispersión, los cuartiles "
        "y posibles valores atípicos."
    )

    columnas = obtener_columnas_numericas(df)

    if not columnas:
        st.warning(
            "El archivo no contiene columnas numéricas."
        )
        return

    columna = st.selectbox(
        "Selecciona una variable numérica",
        columnas,
        key="boxplot_variable"
    )

    with st.spinner("Generando diagrama de caja..."):
        figura = generar_boxplot(
            df,
            columna
        )

    st.plotly_chart(
        figura,
        width="stretch",
        key=f"boxplot_{columna}"
    )


def mostrar_categorias(df):
    """
    Permite seleccionar una variable categórica
    y genera únicamente su gráfico de barras.
    """

    st.subheader(" ◉ Distribución categórica")

    st.caption(
        "Compara la frecuencia de las categorías "
        "presentes en una variable."
    )

    columnas = obtener_columnas_categoricas(df)

    if not columnas:
        st.warning(
            "No existen variables categóricas apropiadas "
            "para generar este gráfico."
        )
        return

    columna = st.selectbox(
        "Selecciona una variable categórica",
        columnas,
        key="categoria_variable"
    )

    with st.spinner("Generando gráfico de barras..."):
        figura = generar_barras(
            df,
            columna
        )

    st.plotly_chart(
        figura,
        width="stretch",
        key=f"categorias_{columna}"
    )