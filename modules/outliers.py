import pandas as pd


def detectar_outliers_iqr(df):
    """
    Detecta valores atípicos en todas las columnas numéricas
    utilizando el método del rango intercuartílico (IQR).

    Retorna:
        resumen: DataFrame con resultados por variable.
        registros_outliers: DataFrame con los registros detectados.
    """

    columnas_numericas = df.select_dtypes(include="number").columns

    resultados = []
    indices_outliers = set()

    for columna in columnas_numericas:
        serie = df[columna].dropna()

        if serie.empty:
            continue

        q1 = serie.quantile(0.25)
        q3 = serie.quantile(0.75)
        iqr = q3 - q1

        limite_inferior = q1 - (1.5 * iqr)
        limite_superior = q3 + (1.5 * iqr)

        mascara = (
            (df[columna] < limite_inferior)
            | (df[columna] > limite_superior)
        )

        cantidad_outliers = int(mascara.sum())

        indices_detectados = df.index[mascara].tolist()
        indices_outliers.update(indices_detectados)

        porcentaje = (
            (cantidad_outliers / len(df)) * 100
            if len(df) > 0
            else 0
        )

        resultados.append(
            {
                "Variable": columna,
                "Q1": round(q1, 2),
                "Q3": round(q3, 2),
                "IQR": round(iqr, 2),
                "Límite inferior": round(limite_inferior, 2),
                "Límite superior": round(limite_superior, 2),
                "Cantidad de outliers": cantidad_outliers,
                "Porcentaje": round(porcentaje, 2)
            }
        )

    resumen = pd.DataFrame(resultados)

    if indices_outliers:
        registros_outliers = df.loc[
            sorted(indices_outliers)
        ].copy()

        registros_outliers.insert(
            0,
            "Índice original",
            registros_outliers.index
        )

        registros_outliers = registros_outliers.reset_index(drop=True)

    else:
        registros_outliers = pd.DataFrame()

    return resumen, registros_outliers


def obtener_total_outliers(resumen):
    """
    Obtiene el total de valores atípicos encontrados
    entre todas las variables analizadas.
    """

    if resumen.empty:
        return 0

    return int(
        resumen["Cantidad de outliers"].sum()
    )


def obtener_variables_con_outliers(resumen):
    """
    Retorna únicamente las variables que contienen
    uno o más valores atípicos.
    """

    if resumen.empty:
        return pd.DataFrame()

    return resumen[
        resumen["Cantidad de outliers"] > 0
    ].reset_index(drop=True)