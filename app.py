import streamlit as st

from modules.data_processing import (
    cargar_archivo,
    detectar_tipos_columnas,
    obtener_resumen_general
)
from modules.outliers import (
    detectar_outliers_iqr,
    obtener_total_outliers
)
from modules.statistics import calcular_estadisticas

from utils.style_loader import cargar_estilos

from views.clustering_view import mostrar_clustering
from views.correlacion_view import mostrar_correlacion
from views.dashboard_components import (
    mostrar_banner_final,
    mostrar_encabezado,
    mostrar_informacion_sidebar,
    mostrar_marca_sidebar,
    mostrar_tarjetas
)
from views.estadisticas_view import mostrar_estadisticas
from views.graficos_view import (
    mostrar_boxplot,
    mostrar_categorias,
    mostrar_histograma
)
from views.outliers_view import mostrar_outliers
from views.resumen_view import mostrar_resumen
from views.limpieza_view import mostrar_limpieza


st.set_page_config(
    page_title="Analizador Inteligente de Datos",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)


def calcular_indicadores_dashboard(df):
    """
    Calcula los indicadores generales mostrados
    en el resumen principal del dashboard.
    """

    columnas_numericas = df.select_dtypes(
        include="number"
    ).columns

    columnas_categoricas = [
        columna
        for columna in df.columns
        if columna not in columnas_numericas
    ]

    resumen_outliers, _ = detectar_outliers_iqr(df)

    total_outliers = obtener_total_outliers(
        resumen_outliers
    )

    total_celdas_numericas = (
        len(df) * len(columnas_numericas)
    )

    porcentaje_outliers = (
        total_outliers / total_celdas_numericas * 100
        if total_celdas_numericas > 0
        else 0
    )

    return {
        "numericas": len(columnas_numericas),
        "categoricas": len(columnas_categoricas),
        "porcentaje_outliers": porcentaje_outliers
    }


def mostrar_pantalla_inicial():
    """
    Muestra la bienvenida antes de cargar un archivo.
    """

    st.info(
        "Utiliza la barra lateral para cargar un archivo "
        "CSV o Excel y comenzar el análisis automático."
    )


def ejecutar_aplicacion():
    """
    Coordina la navegación principal del sistema.
    """

    cargar_estilos()
    mostrar_marca_sidebar()
    mostrar_encabezado()

    st.sidebar.subheader("Carga de datos")

    archivo = st.sidebar.file_uploader(
        "Subir archivo",
        type=["csv", "xlsx"],
        help="Selecciona un archivo CSV o Excel."
    )

    if archivo is None:

        st.session_state.pop(
            "df_limpio",
            None
        )

        st.session_state.pop(
            "archivo_actual",
            None
        )

        mostrar_informacion_sidebar()
        mostrar_pantalla_inicial()

        return

    try:

        with st.spinner(
            "Procesando archivo..."
        ):

            df = cargar_archivo(
                archivo
            )

    except Exception as error:

        st.error(
            f"No fue posible procesar el archivo: {error}"
        )

        return

    # -------------------------------------------------
    # CONTROL DEL ARCHIVO ACTUAL
    # -------------------------------------------------

    identificador_archivo = (
        archivo.name,
        archivo.size
    )

    # Si se cargó un archivo diferente,
    # se elimina la limpieza anterior.

    if st.session_state.get(
        "archivo_actual"
    ) != identificador_archivo:

        st.session_state[
            "archivo_actual"
        ] = identificador_archivo

        st.session_state.pop(
            "df_limpio",
            None
        )

    # -------------------------------------------------
    # DATAFRAME ACTIVO
    # -------------------------------------------------

    if "df_limpio" in st.session_state:

        df_activo = st.session_state[
            "df_limpio"
        ]

    else:

        df_activo = df

    # -------------------------------------------------
    # PROCESAMIENTO DEL DATASET
    # -------------------------------------------------

    resumen = obtener_resumen_general(
        df_activo
    )

    tipos = detectar_tipos_columnas(
        df_activo
    )

    estadisticas = calcular_estadisticas(
        df_activo
    )

    indicadores = calcular_indicadores_dashboard(
        df_activo
    )

    # -------------------------------------------------
    # NAVEGACIÓN
    # -------------------------------------------------

    st.sidebar.subheader(
        "Navegación"
    )

    opcion = st.sidebar.radio(
        "Selecciona una sección",
        [
            "⌂  Resumen",
            "☰  Variables y estadísticas",
            "🧹  Limpieza de datos",
            "▥  Histograma",
            "◫  Diagrama de caja",
            "◉  Variables categóricas",
            "⛓  Correlación",
            "△  Casos atípicos",
            "◎  Agrupamiento"
        ],
        label_visibility="collapsed"
    )

    mostrar_informacion_sidebar()

    # -------------------------------------------------
    # RESUMEN
    # -------------------------------------------------

    if opcion == "⌂  Resumen":

        mostrar_tarjetas(
            filas=resumen["filas"],
            columnas=resumen["columnas"],
            numericas=indicadores[
                "numericas"
            ],
            categoricas=indicadores[
                "categoricas"
            ],
            porcentaje_outliers=indicadores[
                "porcentaje_outliers"
            ]
        )

        mostrar_resumen(
            df_activo,
            resumen
        )

        mostrar_banner_final()

    # -------------------------------------------------
    # ESTADÍSTICAS
    # -------------------------------------------------

    elif opcion == "☰  Variables y estadísticas":

        mostrar_estadisticas(
            tipos,
            estadisticas
        )

    # -------------------------------------------------
    # LIMPIEZA
    # -------------------------------------------------

    elif opcion == "🧹  Limpieza de datos":

        mostrar_limpieza(
            df
        )

    # -------------------------------------------------
    # HISTOGRAMA
    # -------------------------------------------------

    elif opcion == "▥  Histograma":

        mostrar_histograma(
            df_activo
        )

    # -------------------------------------------------
    # DIAGRAMA DE CAJA
    # -------------------------------------------------

    elif opcion == "◫  Diagrama de caja":

        mostrar_boxplot(
            df_activo
        )

    # -------------------------------------------------
    # VARIABLES CATEGÓRICAS
    # -------------------------------------------------

    elif opcion == "◉  Variables categóricas":

        mostrar_categorias(
            df_activo
        )

    # -------------------------------------------------
    # CORRELACIÓN
    # -------------------------------------------------

    elif opcion == "⛓  Correlación":

        mostrar_correlacion(
            df_activo
        )

    # -------------------------------------------------
    # OUTLIERS
    # -------------------------------------------------

    elif opcion == "△  Casos atípicos":

        mostrar_outliers(
            df_activo
        )

    # -------------------------------------------------
    # CLUSTERING
    # -------------------------------------------------

    elif opcion == "◎  Agrupamiento":

        mostrar_clustering(
            df_activo
        )


if __name__ == "__main__":
    ejecutar_aplicacion()