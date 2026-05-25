import json
import pandas as pd

COLUMNAS_INSTITUCIONALES = [
    'Número', 'Escuela', 'Nivel', 'Nivel_Unificado',
    'Gestión', 'Supervisión', 'Departamento', 'Localidad',
    'zona', 'AMBITO', 'Regional'
]


def agrupar_datos_institucionales(df: pd.DataFrame) -> pd.DataFrame:
    """
    Genera un DataFrame con Escuela_ID y datos institucionales como JSON string
    (una fila por escuela).
    """
    rows = []
    for escuela_id, group in df.groupby('Escuela_ID'):
        datos = group[COLUMNAS_INSTITUCIONALES].iloc[0].to_dict()
        rows.append({
            'Escuela_ID': int(escuela_id),
            'datos_institucionales': json.dumps(datos, ensure_ascii=False)
        })
    return pd.DataFrame(rows)


def filtrar_datos_institucionales(escuela_id, df_institucional: pd.DataFrame) -> dict:
    """
    Retorna los datos institucionales de una escuela como diccionario.

    Parámetros:
        escuela_id: ID de la escuela
        df_institucional: DataFrame con columna 'datos_institucionales' (JSON string)
                         o columnas directas (sin JSON)

    Retorna:
        dict con los datos institucionales, o None si no se encuentra
    """
    filtrado = df_institucional[df_institucional['Escuela_ID'] == escuela_id]
    if filtrado.empty:
        return None

    if 'datos_institucionales' in filtrado.columns:
        raw = filtrado.iloc[0]['datos_institucionales']
        if isinstance(raw, str):
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return None
        return raw

    return filtrado.iloc[0].drop('Escuela_ID').to_dict()
