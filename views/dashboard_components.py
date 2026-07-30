import streamlit as st


def mostrar_encabezado():
    """
    Muestra el encabezado principal del sistema.
    """

    st.title("◈ Analizador Inteligente de Datos")

    st.caption(
        "Análisis exploratorio automático, estadístico y visual."
    )


def mostrar_marca_sidebar():
    """
    Muestra la identidad del sistema en la barra lateral.
    """

    st.sidebar.title("◈ Analizador")
    st.sidebar.caption("Inteligencia aplicada al análisis de datos")
    st.sidebar.divider()


def mostrar_informacion_sidebar():
    """
    Muestra información sobre las funciones del sistema.
    """

    st.sidebar.info(
        "💡 El sistema aplica estadísticas e inteligencia artificial "
        "para detectar patrones, correlaciones, valores atípicos "
        "y agrupamientos."
    )


def mostrar_tarjetas(
    filas,
    columnas,
    numericas,
    categoricas,
    porcentaje_outliers
):
    """
    Muestra los indicadores principales del conjunto de datos.
    """

    fila1 = st.columns(3)

    fila1[0].metric(
        "◫ Filas",
        f"{filas:,}",
        help="Cantidad total de registros."
    )

    fila1[1].metric(
        "▦ Columnas",
        columnas,
        help="Cantidad total de variables."
    )

    fila1[2].metric(
        "☰ Variables numéricas",
        numericas,
        help="Columnas reconocidas como numéricas."
    )

    fila2 = st.columns(3)

    fila2[0].metric(
        "◉ Variables categóricas",
        categoricas,
        help="Columnas reconocidas como categóricas."
    )

    fila2[1].metric(
        "⚠  Valores atípicos",
        f"{porcentaje_outliers:.1f}%",
        help="Porcentaje de valores atípicos detectados."
    )

    fila2[2].metric(
        "◎ Técnicas de IA",
        "2",
        help="Detección de outliers y clustering K-Means."
    )


def mostrar_banner_final():
    """
    Muestra un mensaje al finalizar el análisis.
    """

    st.success(
        "✨ Archivo analizado correctamente. "
        "Utiliza el menú lateral para consultar cada resultado."
    )