import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff


def obtener_columnas_numericas(df):
    """
    Obtiene las columnas numéricas disponibles.
    """

    return df.select_dtypes(
        include="number"
    ).columns.tolist()


def obtener_columnas_categoricas(df):
    """
    Obtiene columnas categóricas que sean útiles
    para generar gráficos de distribución.
    """

    columnas = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    columnas_validas = []

    for columna in columnas:
        cantidad_unicos = df[columna].nunique(
            dropna=True
        )

        # Evita columnas como nombres, correos o identificadores
        if 1 < cantidad_unicos <= 30:
            columnas_validas.append(columna)

    return columnas_validas


def generar_histograma(df, columna):
    """
    Genera un histograma para una columna numérica.
    """

    figura = px.histogram(
        df,
        x=columna,
        nbins=25,
        title=f"Distribución de {columna}",
        template="plotly_dark"
    )

    figura.update_layout(
        height=500,
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        )
    )

    return figura


def generar_boxplot(df, columna):
    """
    Genera un boxplot para una columna numérica.
    """

    figura = px.box(
        df,
        y=columna,
        points="outliers",
        title=f"Diagrama de caja de {columna}",
        template="plotly_dark"
    )

    figura.update_layout(
        height=500,
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        )
    )

    return figura


def generar_barras(df, columna):
    """
    Genera un gráfico de barras para una variable categórica.
    """

    conteo = (
        df[columna]
        .fillna("Sin dato")
        .astype(str)
        .value_counts()
        .head(20)
        .reset_index()
    )

    conteo.columns = [
        "Categoría",
        "Cantidad"
    ]

    figura = px.bar(
        conteo,
        x="Categoría",
        y="Cantidad",
        title=f"Distribución de {columna}",
        template="plotly_dark"
    )

    figura.update_layout(
        height=520,
        xaxis_tickangle=-35,
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=80
        )
    )

    return figura


def generar_heatmap(df):
    """
    Genera el mapa de correlación entre columnas numéricas.
    """

    columnas = df.select_dtypes(
        include="number"
    )

    if columnas.shape[1] < 2:
        return None

    # Evita mapas demasiado grandes
    columnas = columnas.iloc[:, :15]

    correlacion = columnas.corr()

    figura = ff.create_annotated_heatmap(
        z=correlacion.values,
        x=list(correlacion.columns),
        y=list(correlacion.index),
        annotation_text=correlacion.round(2).values,
        showscale=True
    )

    figura.update_layout(
        title="Mapa de correlación",
        template="plotly_dark",
        height=650,
        margin=dict(
            l=60,
            r=30,
            t=70,
            b=60
        )
    )

    return figura


def generar_scatter(df, columna_x=None, columna_y=None):
    """
    Genera un gráfico de dispersión entre dos variables.
    """

    columnas = obtener_columnas_numericas(df)

    if len(columnas) < 2:
        return None

    if columna_x is None:
        columna_x = columnas[0]

    if columna_y is None:
        columna_y = columnas[1]

    figura = px.scatter(
        df,
        x=columna_x,
        y=columna_y,
        title=f"Relación entre {columna_x} y {columna_y}",
        template="plotly_dark"
    )

    figura.update_layout(
        height=540,
        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        )
    )

    return figura