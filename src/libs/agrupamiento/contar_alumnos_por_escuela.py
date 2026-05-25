import pandas as pd
from src.libs.agrupamiento.validar_columna import validar_columnas
from src.libs.agrupamiento.filtrado_condicional import aplicar_condiciones_avanzadas


def contar_alumnos_por_escuela_group(dataframe: pd.DataFrame) -> pd.DataFrame:
    faltantes = validar_columnas(dataframe, ['Escuela_ID', 'Alumno_ID'])
    if faltantes:
        raise ValueError(f'Columnas faltantes: {faltantes}')
    return (
        dataframe
        .groupby('Escuela_ID')
        .agg({'Alumno_ID': 'nunique'})
        .reset_index()
        .rename(columns={'Alumno_ID': 'matricula_por_escuela'})
    )


def contar_alumnos_por_escuela_filter(
    escuela_id, dataframe: pd.DataFrame,
    show_index: bool = True,
    columns: list = None,
    orientacion: str = 'records',
    condiciones: dict = None
):
    try:
        df_filtrado = dataframe[dataframe['Escuela_ID'] == escuela_id]
        if condiciones:
            df_filtrado = aplicar_condiciones_avanzadas(df_filtrado, condiciones)
        if df_filtrado.empty:
            return [{'Escuela_ID': escuela_id, 'matricula_por_escuela': 0}]
        if columns:
            faltantes = set(columns) - set(df_filtrado.columns)
            if faltantes:
                raise ValueError(f'Columnas faltantes en filtrado: {faltantes}')
            df_filtrado = df_filtrado[columns]
        if not show_index:
            df_filtrado = df_filtrado.reset_index(drop=True)
        return df_filtrado.to_dict(orient=orientacion)
    except Exception as e:
        raise ValueError(f'Error al filtrar: {e}')
