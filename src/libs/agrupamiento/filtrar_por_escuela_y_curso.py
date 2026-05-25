import pandas as pd
from src.libs.agrupamiento.filtrado_condicional import aplicar_condiciones_avanzadas


def filtrar_por_escuela_y_curso(df, escuela_id, curso_normalizado,
                                 reset_index=True, columns=None,
                                 orientacion='records', condiciones=None):
    """
    Filtra un DataFrame por Escuela_ID y Curso normalizado sin agrupar.

    Parámetros:
        df: DataFrame con datos de alumnos (procesado, no agrupado)
        escuela_id: ID de la escuela
        curso_normalizado: nombre del curso (ej. '1°', '2°')
        reset_index: si True, resetea el índice del resultado
        columns: lista de columnas a conservar (None = todas)
        orientacion: formato de salida ('records', 'dict', 'list', etc.)
        condiciones: dict con filtros adicionales para aplicar_condiciones_avanzadas

    Retorna:
        lista o dict según orientacion; lista vacía si no hay datos
    """
    try:
        if (escuela_id not in df['Escuela_ID'].unique()) or \
           (curso_normalizado not in df['Curso '].unique()):
            return []

        filtrado = df[(df['Escuela_ID'] == escuela_id) & (df['Curso '] == curso_normalizado)]

        if condiciones:
            filtrado = aplicar_condiciones_avanzadas(filtrado, condiciones)

        if columns:
            faltantes = set(columns) - set(filtrado.columns)
            if faltantes:
                raise ValueError(f'Columnas faltantes: {faltantes}')
            filtrado = filtrado[columns]

        if reset_index:
            filtrado = filtrado.reset_index(drop=True)

        return filtrado.to_dict(orient=orientacion)

    except Exception as e:
        raise ValueError(f'Error al filtrar DataFrame: {e}')
