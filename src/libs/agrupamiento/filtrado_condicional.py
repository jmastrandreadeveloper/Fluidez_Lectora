import pandas as pd


def aplicar_condiciones_avanzadas(dataframe: pd.DataFrame, condiciones: dict) -> pd.DataFrame:
    if not isinstance(condiciones, dict):
        raise ValueError(f"Se esperaba un diccionario, se recibió {type(condiciones).__name__}")

    logic_and = condiciones.pop('AND', True)
    filtros = []

    for columna, criterio in condiciones.items():
        if columna not in dataframe.columns:
            raise ValueError(f"La columna '{columna}' no existe en el DataFrame.")
        if isinstance(criterio, list):
            filtros.append(f'`{columna}` in {criterio}')
        elif isinstance(criterio, dict) and 'range' in criterio:
            rango = criterio['range']
            filtros.append(f'`{columna}` >= {rango[0]} and `{columna}` <= {rango[1]}')
        else:
            filtros.append(f'`{columna}` == {repr(criterio)}')

    if not filtros:
        return dataframe

    query_str = (' and ' if logic_and else ' or ').join(filtros)
    try:
        return dataframe.query(query_str)
    except Exception as e:
        raise ValueError(f"Error al aplicar filtros: {e}")
