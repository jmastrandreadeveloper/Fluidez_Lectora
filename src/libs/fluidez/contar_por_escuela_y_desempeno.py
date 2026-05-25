import pandas as pd
from src.libs.agrupamiento.validar_columna import validar_columnas
from src.libs.agrupamiento.filtrado_condicional import aplicar_condiciones_avanzadas


def contar_alumnos_por_escuela_y_desempeno_group(dataframe: pd.DataFrame) -> pd.DataFrame:
    faltantes = [col for col in ['Escuela_ID', 'DESEMPEÑO', 'Alumno_ID'] if col not in dataframe.columns]
    if faltantes:
        raise ValueError(f'Columnas faltantes: {faltantes}')
    result = dataframe.groupby(['Escuela_ID', 'DESEMPEÑO']).agg({'Alumno_ID': 'count'})
    result.rename(columns={'Alumno_ID': 'matricula_por_escuela_y_desempeño'}, inplace=True)
    result.reset_index(inplace=True)
    return result


def filtrar_alumnos_por_escuela_y_desempeno(
    escuela_id, dataframe: pd.DataFrame,
    show_index: bool = True,
    columns: list = None,
    orientacion: str = 'records',
    condiciones: dict = None
):
    try:
        if escuela_id not in dataframe['Escuela_ID'].unique():
            return []
        df_filtrado = dataframe[dataframe['Escuela_ID'] == escuela_id]
        if condiciones:
            df_filtrado = aplicar_condiciones_avanzadas(df_filtrado, condiciones)
            for campo, valor in condiciones.items():
                if isinstance(valor, list) and campo in df_filtrado.columns:
                    df_filtrado[campo] = pd.Categorical(df_filtrado[campo], categories=valor, ordered=True)
                    df_filtrado = df_filtrado.sort_values(by=campo).reset_index(drop=True)
        if columns:
            faltantes = set(columns) - set(df_filtrado.columns)
            if faltantes:
                raise ValueError(f'Columnas faltantes: {faltantes}')
            df_filtrado = df_filtrado[columns]
        if not show_index:
            df_filtrado = df_filtrado.reset_index(drop=True)
        return df_filtrado.to_dict(orient=orientacion)
    except Exception as e:
        raise ValueError(f'Error al filtrar: {e}')
