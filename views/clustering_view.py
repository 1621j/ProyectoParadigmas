import plotly.express as px
import streamlit as st

from modules.clustering import (
    calcular_clustering,
    encontrar_mejor_numero_clusters,
    preparar_datos_clustering
)


def mostrar_clustering(df):
    """
    Muestra el análisis de agrupamiento utilizando K-Means.
    """

    st.subheader("Agrupamiento inteligente con K-Means")

    st.write(
        "El sistema analiza las variables numéricas y agrupa "
        "automáticamente los registros con características similares."
    )

    datos, datos_escalados, columnas = preparar_datos_clustering(df)

    if datos is None:
        st.warning(
            "Se necesitan al menos dos columnas numéricas "
            "y tres registros completos para aplicar clustering."
        )
        return

    evaluacion = encontrar_mejor_numero_clusters(df)

    if evaluacion is not None:

        st.subheader("Selección automática del número de clusters")

        columna1, columna2 = st.columns(2)

        columna1.metric(
            "Número recomendado de clusters",
            evaluacion["mejor_k"]
        )

        columna2.metric(
            "Mejor puntuación de silueta",
            evaluacion["mejor_puntuacion"]
        )

        st.dataframe(
            evaluacion["tabla"],
            width="stretch"
        )

        valor_inicial = evaluacion["mejor_k"]

    else:
        valor_inicial = 2

    maximo_clusters = min(
        6,
        len(datos) - 1
    )

    numero_clusters = st.slider(
        "Selecciona el número de clusters",
        min_value=2,
        max_value=maximo_clusters,
        value=min(
            valor_inicial,
            maximo_clusters
        )
    )

    analisis = calcular_clustering(
        df,
        numero_clusters
    )

    if analisis is None:
        st.error(
            "No fue posible realizar el análisis de clustering."
        )
        return

    st.subheader("Resultado del agrupamiento")

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric(
        "Clusters generados",
        numero_clusters
    )

    columna2.metric(
        "Registros analizados",
        len(analisis["resultado"])
    )

    columna3.metric(
        "Puntuación de silueta",
        analisis["silhouette"]
    )

    st.subheader("Cantidad de registros por cluster")

    st.dataframe(
        analisis["conteo_clusters"],
        width="stretch"
    )

    st.subheader("Registros clasificados")

    st.dataframe(
        analisis["resultado"],
        width="stretch"
    )

    columnas = analisis["columnas"]

    if len(columnas) >= 2:

        st.subheader("Visualización de los clusters")

        columna_x = st.selectbox(
            "Variable para el eje X",
            columnas,
            index=0
        )

        columna_y = st.selectbox(
            "Variable para el eje Y",
            columnas,
            index=1
        )

        figura = px.scatter(
            analisis["resultado"],
            x=columna_x,
            y=columna_y,
            color=analisis["resultado"][
                "Cluster"
            ].astype(str),
            title=(
                f"Agrupamiento según "
                f"{columna_x} y {columna_y}"
            ),
            labels={
                "color": "Cluster"
            },
            template="plotly_dark"
        )

        st.plotly_chart(
            figura,
            width="stretch"
        )

    st.subheader("Centroides del modelo")

    st.caption(
        "Los centroides representan el punto central "
        "de cada agrupación en el espacio normalizado."
    )

    st.dataframe(
        analisis["centroides"],
        width="stretch"
    )