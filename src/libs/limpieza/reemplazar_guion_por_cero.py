import pandas as pd


def reemplazar_guion_por_cero(df: pd.DataFrame, columna: str) -> pd.DataFrame:
    df[columna] = df[columna].replace('-', 0)
    return df
