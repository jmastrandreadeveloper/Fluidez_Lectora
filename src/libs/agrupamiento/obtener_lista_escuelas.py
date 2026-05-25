import pandas as pd


def set_lista_escuelas(dataframe: pd.DataFrame, nombre_operativo: str) -> pd.DataFrame:
    if 'Escuela_ID' not in dataframe.columns:
        raise ValueError("La columna 'Escuela_ID' no existe en el dataframe.")
    escuelas = sorted(set(dataframe['Escuela_ID']))
    return pd.DataFrame({'Operativo': [nombre_operativo], 'Escuela_ID': [escuelas]})


def get_lista_escuelas(df: pd.DataFrame, nombre_operativo: str) -> list:
    df_filtrado = df[df['Operativo'] == nombre_operativo]
    if df_filtrado.empty:
        raise ValueError(f"No se encontró el operativo '{nombre_operativo}'.")
    lista = df_filtrado['Escuela_ID'].values[0]
    if isinstance(lista, str):
        lista = eval(lista)
    return lista
