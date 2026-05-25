import pandas as pd


def remapear_divisiones_por_escuela_curso(
    df: pd.DataFrame,
    col_escuela: str = 'Escuela_ID',
    col_curso: str = 'Curso ',
    col_division: str = 'División',
    col_division_id: str = 'División_ID'
) -> pd.DataFrame:
    df = df.copy()
    nueva_division = pd.Series(index=df.index, dtype='object')

    for (escuela, curso), grupo in df.groupby([col_escuela, col_curso]):
        divs_ordenadas = (
            grupo[[col_division, col_division_id]]
            .drop_duplicates()
            .sort_values(by=col_division_id)
        )
        mapping = {old: str(i + 1) for i, old in enumerate(divs_ordenadas[col_division])}
        nueva_division.loc[grupo.index] = grupo[col_division].map(mapping)

    df[col_division] = nueva_division
    return df
