import streamlit as st


def mostrar_resumen(df, resumen):
    """
    Muestra la información general y una vista previa
    del conjunto de datos.
    """

    st.subheader("Información general")

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Filas",
        resumen["filas"]
    )

    columna2.metric(
        "Columnas",
        resumen["columnas"]
    )

    columna3.metric(
        "Datos faltantes",
        resumen["faltantes"]
    )

    columna4.metric(
        "Duplicados",
        resumen["duplicados"]
    )

    st.caption(
        f"Porcentaje total de datos faltantes: "
        f"{resumen['porcentaje_faltantes']}%"
    )

    st.subheader("Vista previa de los datos")

    st.dataframe(
        df,
        width="stretch"
    )