import pandas as pd


def renombrar_columnas(dataframe: pd.DataFrame, diccionario: dict) -> pd.DataFrame:
    dataframe.rename(columns=diccionario, inplace=True)
    return dataframe
