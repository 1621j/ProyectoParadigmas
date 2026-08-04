import streamlit as st

from modules.cleaning import (
    aplicar_limpieza,
    obtener_columnas_con_nulos,
    obtener_resumen_limpieza
)


def mostrar_limpieza(df):
    """
    Muestra las opciones de limpieza básica
    y permite al usuario controlar las acciones.
    """

    st.subheader("🧹 Limpieza básica de datos")

    st.write(
        "Esta sección permite revisar y limpiar valores "
        "nulos y registros duplicados. Las modificaciones "
        "solo se aplican cuando el usuario presiona "
        "'Aplicar limpieza'."
    )

    # -------------------------------------------------
    # RESUMEN INICIAL
    # -------------------------------------------------

    resumen = obtener_resumen_limpieza(df)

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
        "Valores nulos",
        resumen["nulos"]
    )

    columna4.metric(
        "Duplicados",
        resumen["duplicados"]
    )

    # -------------------------------------------------
    # DETALLE DE NULOS
    # -------------------------------------------------

    st.subheader("Valores nulos por columna")

    columnas_nulos = obtener_columnas_con_nulos(df)

    if columnas_nulos.empty:

        st.success(
            "No se encontraron valores nulos "
            "en el conjunto de datos."
        )

    else:

        st.dataframe(
            columnas_nulos,
            width="stretch"
        )

    # -------------------------------------------------
    # OPCIONES DE LIMPIEZA
    # -------------------------------------------------

    st.subheader("Opciones de limpieza")

    tratamiento_nulos = st.selectbox(
        "¿Qué deseas hacer con los valores nulos?",
        [
            "No hacer nada",
            "Eliminar filas con nulos",
            "Rellenar numéricos con la media",
            "Rellenar numéricos con la mediana",
            "Rellenar valores con la moda"
        ],
        key="tratamiento_nulos"
    )

    eliminar_duplicados = st.checkbox(
        "Eliminar registros duplicados",
        value=False,
        key="eliminar_duplicados"
    )

    # -------------------------------------------------
    # INFORMACIÓN SOBRE LA SELECCIÓN
    # -------------------------------------------------

    st.info(
        "Las opciones seleccionadas no modifican los datos "
        "todavía. Presiona el botón para aplicar la limpieza."
    )

    # -------------------------------------------------
    # BOTÓN
    # -------------------------------------------------

    if st.button(
        "🧹 Aplicar limpieza",
        type="primary",
        width="stretch"
    ):

        with st.spinner(
            "Aplicando limpieza de datos..."
        ):

            df_limpio = aplicar_limpieza(
                df=df,
                tratamiento_nulos=tratamiento_nulos,
                eliminar_duplicados_registros=(
                    eliminar_duplicados
                )
            )

        st.session_state["df_limpio"] = df_limpio

        st.success(
            "La limpieza de datos se aplicó correctamente."
        )

    # -------------------------------------------------
    # MOSTRAR RESULTADO
    # -------------------------------------------------

    if "df_limpio" in st.session_state:

        df_limpio = st.session_state[
            "df_limpio"
        ]

        resumen_despues = obtener_resumen_limpieza(
            df_limpio
        )

        st.subheader(
            "Comparación antes y después"
        )

        comparacion = {
            "Indicador": [
                "Filas",
                "Columnas",
                "Valores nulos",
                "Duplicados"
            ],
            "Antes": [
                resumen["filas"],
                resumen["columnas"],
                resumen["nulos"],
                resumen["duplicados"]
            ],
            "Después": [
                resumen_despues["filas"],
                resumen_despues["columnas"],
                resumen_despues["nulos"],
                resumen_despues["duplicados"]
            ]
        }

        st.dataframe(
            comparacion,
            width="stretch",
            hide_index=True
        )

        st.subheader(
            "Datos después de la limpieza"
        )

        st.dataframe(
            df_limpio,
            width="stretch"
        )