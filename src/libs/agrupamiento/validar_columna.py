import pandas as pd


def validar_columnas(dataframe: pd.DataFrame, required_columns: list) -> list:
    return [col for col in required_columns if col not in dataframe.columns]
