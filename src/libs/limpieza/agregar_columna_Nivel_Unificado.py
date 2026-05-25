import pandas as pd


def agregar_columna_Nivel_Unificado(dataframe: pd.DataFrame) -> pd.DataFrame:
    dataframe.loc[:, 'Nivel_Unificado'] = dataframe['Nivel'].replace({
        'Secundario Orientado': 'Secundario',
        'Secundario Técnico': 'Secundario'
    })
    return dataframe
