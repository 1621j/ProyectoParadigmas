import pandas as pd


def obtener_resumen_limpieza(df):
    """
    Obtiene información básica sobre la calidad
    de los datos.
    """

    total_nulos = int(df.isnull().sum().sum())
    total_duplicados = int(df.duplicated().sum())

    return {
        "filas": int(df.shape[0]),
        "columnas": int(df.shape[1]),
        "nulos": total_nulos,
        "duplicados": total_duplicados
    }


def obtener_columnas_con_nulos(df):
    """
    Obtiene las columnas que contienen valores nulos.
    """

    columnas = []

    for columna in df.columns:

        cantidad = int(df[columna].isnull().sum())

        if cantidad > 0:
            columnas.append(
                {
                    "Columna": columna,
                    "Valores nulos": cantidad,
                    "Porcentaje": round(
                        (cantidad / len(df)) * 100,
                        2
                    ) if len(df) > 0 else 0
                }
            )

    return pd.DataFrame(columnas)


def eliminar_filas_con_nulos(df):
    """
    Elimina las filas que contienen al menos
    un valor nulo.
    """

    return df.dropna().reset_index(drop=True)


def rellenar_nulos_media(df):
    """
    Rellena los valores nulos de columnas numéricas
    utilizando la media.
    """

    resultado = df.copy()

    columnas_numericas = resultado.select_dtypes(
        include="number"
    ).columns

    for columna in columnas_numericas:

        if resultado[columna].isnull().any():

            media = resultado[columna].mean()

            if pd.notna(media):
                resultado[columna] = (
                    resultado[columna].fillna(media)
                )

    return resultado


def rellenar_nulos_mediana(df):
    """
    Rellena los valores nulos de columnas numéricas
    utilizando la mediana.
    """

    resultado = df.copy()

    columnas_numericas = resultado.select_dtypes(
        include="number"
    ).columns

    for columna in columnas_numericas:

        if resultado[columna].isnull().any():

            mediana = resultado[columna].median()

            if pd.notna(mediana):
                resultado[columna] = (
                    resultado[columna].fillna(mediana)
                )

    return resultado


def rellenar_nulos_moda(df):
    """
    Rellena los valores nulos utilizando la moda
    de cada columna.
    """

    resultado = df.copy()

    for columna in resultado.columns:

        if resultado[columna].isnull().any():

            moda = resultado[columna].mode()

            if not moda.empty:
                resultado[columna] = (
                    resultado[columna].fillna(moda.iloc[0])
                )

    return resultado


def eliminar_duplicados(df):
    """
    Elimina registros duplicados.
    """

    return df.drop_duplicates().reset_index(drop=True)


def aplicar_limpieza(
    df,
    tratamiento_nulos,
    eliminar_duplicados_registros
):
    """
    Aplica las acciones seleccionadas por el usuario.

    Parámetros:

    tratamiento_nulos:
        - "No hacer nada"
        - "Eliminar filas con nulos"
        - "Rellenar numéricos con la media"
        - "Rellenar numéricos con la mediana"
        - "Rellenar valores con la moda"

    eliminar_duplicados_registros:
        True o False
    """

    resultado = df.copy()

    if tratamiento_nulos == "Eliminar filas con nulos":

        resultado = eliminar_filas_con_nulos(
            resultado
        )

    elif tratamiento_nulos == "Rellenar numéricos con la media":

        resultado = rellenar_nulos_media(
            resultado
        )

    elif tratamiento_nulos == "Rellenar numéricos con la mediana":

        resultado = rellenar_nulos_mediana(
            resultado
        )

    elif tratamiento_nulos == "Rellenar valores con la moda":

        resultado = rellenar_nulos_moda(
            resultado
        )

    if eliminar_duplicados_registros:

        resultado = eliminar_duplicados(
            resultado
        )

    return resultado