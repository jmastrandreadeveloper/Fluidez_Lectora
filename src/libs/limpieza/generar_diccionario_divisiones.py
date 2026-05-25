import pandas as pd


def generar_diccionario_divisiones(
    df: pd.DataFrame,
    col_escuela: str = 'Escuela_ID',
    col_curso: str = 'Curso ',
    col_division_id: str = 'División_ID',
    col_division: str = 'División'
) -> dict:
    diccionario = {}
    df_ordenado = df.sort_values(by=[col_escuela, col_curso, col_division_id])

    for _, fila in df_ordenado.iterrows():
        escuela = fila[col_escuela]
        curso = fila[col_curso]
        division_id = fila[col_division_id]
        nombre_division = fila[col_division]
        diccionario.setdefault(escuela, {}).setdefault(curso, {})[division_id] = nombre_division

    return diccionario
