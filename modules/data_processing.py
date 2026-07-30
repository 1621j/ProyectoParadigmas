import pandas as pd


def cargar_archivo(archivo):
    """
    Recibe un archivo CSV o Excel y lo convierte en un DataFrame.
    Detecta automáticamente el separador de los archivos CSV.
    """

    nombre = archivo.name.lower()

    if nombre.endswith(".csv"):

        try:
            # Detecta automáticamente el separador
            return pd.read_csv(
                archivo,
                sep=None,
                engine="python"
            )

        except Exception:

            archivo.seek(0)

            try:
                return pd.read_csv(
                    archivo,
                    sep=";"
                )

            except Exception:

                archivo.seek(0)

                return pd.read_csv(
                    archivo,
                    sep=","
                )

    if nombre.endswith(".xlsx"):
        return pd.read_excel(archivo)

    raise ValueError("Formato de archivo no compatible.")


def detectar_tipos_columnas(df):
    """
    Clasifica automáticamente las columnas del DataFrame.
    """

    tipos = []

    for columna in df.columns:

        serie = df[columna]

        if pd.api.types.is_numeric_dtype(serie):
            tipo = "Numérica"

        elif pd.api.types.is_datetime64_any_dtype(serie):
            tipo = "Temporal"

        elif pd.api.types.is_bool_dtype(serie):
            tipo = "Lógica"

        elif serie.nunique(dropna=True) <= 20:
            tipo = "Categórica"

        else:
            tipo = "Texto"

        tipos.append(
            {
                "Columna": columna,
                "Tipo detectado": tipo,
                "Valores únicos": int(serie.nunique(dropna=True)),
                "Datos faltantes": int(serie.isnull().sum())
            }
        )

    return pd.DataFrame(tipos)


def obtener_resumen_general(df):
    """
    Devuelve información general del conjunto de datos.
    """

    total_celdas = df.shape[0] * df.shape[1]

    faltantes = int(df.isnull().sum().sum())

    duplicados = int(df.duplicated().sum())

    porcentaje_faltantes = (
        (faltantes / total_celdas) * 100
        if total_celdas > 0
        else 0
    )

    return {
        "filas": int(df.shape[0]),
        "columnas": int(df.shape[1]),
        "faltantes": faltantes,
        "porcentaje_faltantes": round(porcentaje_faltantes, 2),
        "duplicados": duplicados
    }