import pandas as pd


def group_lista_cursos_normalizados(dataframe: pd.DataFrame) -> pd.DataFrame:
    faltantes = [col for col in ['Escuela_ID', 'Curso '] if col not in dataframe.columns]
    if faltantes:
        raise ValueError(f'Columnas faltantes: {faltantes}')
    result = dataframe.groupby('Escuela_ID')['Curso '].agg(lambda x: sorted(set(x)))
    return result.reset_index()


def filter_lista_cursos_normalizados(escuela_id, dataframe: pd.DataFrame) -> list:
    df_filtrado = dataframe[dataframe['Escuela_ID'] == escuela_id]
    if df_filtrado.empty:
        raise ValueError(f"No se encontraron datos para Escuela_ID '{escuela_id}'.")
    valor = df_filtrado.iloc[0]['Curso ']
    if isinstance(valor, str):
        valor = eval(valor)
    return valor
