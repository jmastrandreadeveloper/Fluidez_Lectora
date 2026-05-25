import pandas as pd


def reordenar_columnas(dataframe: pd.DataFrame, lista_de_columnas: list) -> pd.DataFrame:
    presentes = [col for col in lista_de_columnas if col in dataframe.columns]
    faltantes = [col for col in lista_de_columnas if col not in dataframe.columns]
    if faltantes:
        print(f"Advertencia: columnas no encontradas (se ignoran): {faltantes}")
    return dataframe[presentes]
