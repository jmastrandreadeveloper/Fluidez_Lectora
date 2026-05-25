import pandas as pd


def ordenar_df_por_columna(df: pd.DataFrame, columna: str, ascendente: bool = True) -> pd.DataFrame:
    return df.sort_values(by=columna, ascending=ascendente)
