import pandas as pd


def calcular_estadisticas(df):
    """
    Calcula estadísticas descriptivas
    para todas las columnas numéricas.
    """

    columnas_numericas = df.select_dtypes(include="number")

    resultados = []

    for columna in columnas_numericas.columns:

        serie = columnas_numericas[columna]

        resultados.append({

            "Variable": columna,

            "Media": round(serie.mean(),2),

            "Mediana": round(serie.median(),2),

            "Moda": serie.mode().iloc[0] if not serie.mode().empty else "",

            "Mínimo": serie.min(),

            "Máximo": serie.max(),

            "Desv. Estándar": round(serie.std(),2),

            "Varianza": round(serie.var(),2),

            "Asimetría": round(serie.skew(),2),

            "Curtosis": round(serie.kurt(),2)

        })

    return pd.DataFrame(resultados)