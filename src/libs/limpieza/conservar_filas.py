import pandas as pd


def conservar_filas(dataframe: pd.DataFrame, columna: str, valores_a_conservar: list) -> pd.DataFrame:
    if columna not in dataframe.columns:
        raise ValueError(f"La columna '{columna}' no existe en el DataFrame.")
    if not valores_a_conservar:
        raise ValueError("La lista de valores a conservar no puede estar vacía.")
    mascara = dataframe[columna].isin(valores_a_conservar)
    if not mascara.any():
        raise ValueError("Ninguna fila cumple con los valores especificados para conservar.")
    return dataframe[mascara]
