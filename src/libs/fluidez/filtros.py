import pandas as pd


def get_alumnos_incluidos_SI(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe['Incluido'] == 'Si']


def get_alumnos_incluidos_NO(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe['Incluido'] == 'No']


def get_alumnos_con_DESEMPEÑO(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe['DESEMPEÑO'] != '-']


def get_alumnos_sin_DESEMPEÑO(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe[dataframe['DESEMPEÑO'] == '-']


def get_alumnos_menor_300_palabras(dataframe: pd.DataFrame) -> pd.DataFrame:
    df = dataframe.copy()
    df['Cant. palabras'] = pd.to_numeric(df['Cant. palabras'], errors='coerce')
    return df[df['Cant. palabras'] < 300].copy()


def get_alumnos_mayor_300_palabras(dataframe: pd.DataFrame) -> pd.DataFrame:
    df = dataframe.copy()
    df['Cant. palabras'] = pd.to_numeric(df['Cant. palabras'], errors='coerce')
    return df[df['Cant. palabras'] >= 300].copy()
