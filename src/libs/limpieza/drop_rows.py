import pandas as pd


def drop_rows(dataframe: pd.DataFrame, column: str, valores_a_eliminar) -> pd.DataFrame:
    return dataframe.loc[~dataframe[column].astype(str).isin(map(str, valores_a_eliminar))]


def drop_rows_advanced(dataframe: pd.DataFrame, conditions: dict, logic: str = 'AND') -> pd.DataFrame:
    if logic not in ['AND', 'OR']:
        raise ValueError("El parámetro 'logic' debe ser 'AND' o 'OR'.")

    filtros = []
    for column, (operator, value) in conditions.items():
        if column not in dataframe.columns:
            raise ValueError(f"La columna '{column}' no existe en el DataFrame.")
        if operator == '==':
            filtros.append(dataframe[column] == value)
        elif operator == '!=':
            filtros.append(dataframe[column] != value)
        elif operator == '<':
            filtros.append(dataframe[column] < value)
        elif operator == '>':
            filtros.append(dataframe[column] > value)
        elif operator == '<=':
            filtros.append(dataframe[column] <= value)
        elif operator == '>=':
            filtros.append(dataframe[column] >= value)
        elif operator == 'in':
            filtros.append(dataframe[column].isin(value))
        elif operator == 'not in':
            filtros.append(~dataframe[column].isin(value))
        else:
            raise ValueError(f"Operador no soportado: {operator}")

    filtro_final = filtros[0]
    for f in filtros[1:]:
        filtro_final = filtro_final & f if logic == 'AND' else filtro_final | f

    return dataframe.loc[~filtro_final]
