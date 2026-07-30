import pandas as pd

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score


def preparar_datos_clustering(df):
    """
    Selecciona las columnas numéricas y elimina filas
    con valores faltantes para preparar el clustering.
    """

    columnas_numericas = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(columnas_numericas) < 2:
        return None, None, None

    datos = df[columnas_numericas].copy()
    datos = datos.dropna()

    if len(datos) < 3:
        return None, None, None

    escalador = StandardScaler()
    datos_escalados = escalador.fit_transform(datos)

    return datos, datos_escalados, columnas_numericas


def calcular_clustering(df, numero_clusters):
    """
    Aplica K-Means al conjunto de datos numérico.
    """

    datos, datos_escalados, columnas = preparar_datos_clustering(df)

    if datos is None:
        return None

    if numero_clusters >= len(datos):
        return None

    modelo = KMeans(
        n_clusters=numero_clusters,
        random_state=42,
        n_init=10
    )

    etiquetas = modelo.fit_predict(
        datos_escalados
    )

    resultado = datos.copy()
    resultado["Cluster"] = etiquetas + 1

    puntuacion_silueta = None

    if numero_clusters > 1:
        puntuacion_silueta = silhouette_score(
            datos_escalados,
            etiquetas
        )

    conteo_clusters = (
        resultado["Cluster"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    conteo_clusters.columns = [
        "Cluster",
        "Cantidad de registros"
    ]

    centroides_escalados = modelo.cluster_centers_

    centroides = pd.DataFrame(
        centroides_escalados,
        columns=columnas
    )

    centroides.insert(
        0,
        "Cluster",
        range(1, numero_clusters + 1)
    )

    return {
        "resultado": resultado,
        "conteo_clusters": conteo_clusters,
        "centroides": centroides,
        "columnas": columnas,
        "silhouette": (
            round(puntuacion_silueta, 3)
            if puntuacion_silueta is not None
            else None
        )
    }


def encontrar_mejor_numero_clusters(df, maximo_clusters=6):
    """
    Evalúa distintos valores de K utilizando
    la puntuación de silueta.
    """

    datos, datos_escalados, columnas = preparar_datos_clustering(df)

    if datos is None:
        return None

    maximo_permitido = min(
        maximo_clusters,
        len(datos) - 1
    )

    resultados = []

    for cantidad in range(2, maximo_permitido + 1):

        modelo = KMeans(
            n_clusters=cantidad,
            random_state=42,
            n_init=10
        )

        etiquetas = modelo.fit_predict(
            datos_escalados
        )

        puntuacion = silhouette_score(
            datos_escalados,
            etiquetas
        )

        resultados.append(
            {
                "Número de clusters": cantidad,
                "Puntuación de silueta": round(
                    puntuacion,
                    3
                )
            }
        )

    if not resultados:
        return None

    tabla_resultados = pd.DataFrame(
        resultados
    )

    mejor_fila = tabla_resultados.loc[
        tabla_resultados[
            "Puntuación de silueta"
        ].idxmax()
    ]

    return {
        "tabla": tabla_resultados,
        "mejor_k": int(
            mejor_fila["Número de clusters"]
        ),
        "mejor_puntuacion": float(
            mejor_fila["Puntuación de silueta"]
        )
    }