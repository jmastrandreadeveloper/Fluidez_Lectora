import pandas as pd


def set_lista_supervisiones(dataframe: pd.DataFrame, nombre_operativo: str) -> pd.DataFrame:
    if 'Supervisión' not in dataframe.columns:
        raise ValueError("La columna 'Supervisión' no existe en el dataframe.")
    supervisiones = sorted(set(dataframe['Supervisión']))
    return pd.DataFrame({'Operativo': [nombre_operativo], 'Supervisión': [supervisiones]})


def get_lista_supervisiones(df: pd.DataFrame, nombre_operativo: str) -> list:
    df_filtrado = df[df['Operativo'] == nombre_operativo]
    if df_filtrado.empty:
        raise ValueError(f"No se encontró el operativo '{nombre_operativo}'.")
    lista = df_filtrado['Supervisión'].values[0]
    if isinstance(lista, str):
        lista = eval(lista)
    return lista
