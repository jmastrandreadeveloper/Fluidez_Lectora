import pandas as pd


def quitar_columnas(dataframe: pd.DataFrame, columnas_a_quitar: list, dejar_filas_unicas: bool = False) -> pd.DataFrame:
    presentes = [col for col in columnas_a_quitar if col in dataframe.columns]
    faltantes = [col for col in columnas_a_quitar if col not in dataframe.columns]
    if faltantes:
        print(f"Advertencia: columnas no encontradas (se ignoran): {faltantes}")
    dataframe = dataframe.drop(columns=presentes)
    if dejar_filas_unicas:
        dataframe = dataframe.drop_duplicates()
    return dataframe
