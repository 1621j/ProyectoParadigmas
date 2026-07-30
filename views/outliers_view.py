import streamlit as st

from modules.outliers import (
    detectar_outliers_iqr,
    obtener_total_outliers,
    obtener_variables_con_outliers
)


def mostrar_outliers(df):
    """
    Muestra los resultados de la detección de valores atípicos
    mediante el método IQR.
    """

    st.subheader("Detección de valores atípicos")

    st.write(
        "El sistema analiza automáticamente las columnas numéricas "
        "y detecta valores fuera de los límites normales utilizando IQR."
    )

    resumen, registros_outliers = detectar_outliers_iqr(df)

    if resumen.empty:
        st.warning(
            "El archivo no contiene columnas numéricas "
            "para detectar valores atípicos."
        )
        return

    total_outliers = obtener_total_outliers(resumen)
    variables_afectadas = obtener_variables_con_outliers(resumen)

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric(
        "Variables analizadas",
        len(resumen)
    )

    columna2.metric(
        "Variables con outliers",
        len(variables_afectadas)
    )

    columna3.metric(
        "Valores atípicos detectados",
        total_outliers
    )

    st.subheader("Resumen por variable")

    st.dataframe(
        resumen,
        width="stretch"
    )

    if variables_afectadas.empty:
        st.success(
            "No se detectaron valores atípicos en el conjunto de datos."
        )

    else:
        st.warning(
            f"Se detectaron valores atípicos en "
            f"{len(variables_afectadas)} variables."
        )

        st.subheader("Variables afectadas")

        st.dataframe(
            variables_afectadas,
            width="stretch"
        )

    st.subheader("Registros que contienen valores atípicos")

    if registros_outliers.empty:
        st.info(
            "No existen registros con valores atípicos."
        )

    else:
        st.dataframe(
            registros_outliers,
            width="stretch"
        )