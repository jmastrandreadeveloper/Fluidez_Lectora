import pandas as pd
import numpy as np
from src.libs.limpieza.reordenar_columnas import reordenar_columnas


_EDAD_REFERENCIA = {
    ('Primario', '1°'): 6, ('Primario', '2°'): 7, ('Primario', '3°'): 8,
    ('Primario', '4°'): 9, ('Primario', '5°'): 10, ('Primario', '6°'): 11, ('Primario', '7°'): 12,
    ('Secundario Orientado', '1°'): 13, ('Secundario Orientado', '2°'): 14,
    ('Secundario Orientado', '3°'): 15, ('Secundario Orientado', '4°'): 16,
    ('Secundario Orientado', '5°'): 17, ('Secundario Orientado', '6°'): 18,
    ('Secundario Técnico', '1°'): 13, ('Secundario Técnico', '2°'): 14,
    ('Secundario Técnico', '3°'): 15, ('Secundario Técnico', '4°'): 16,
    ('Secundario Técnico', '5°'): 17, ('Secundario Técnico', '6°'): 18,
}
_DISTANCIA_MAXIMA = 2


def _get_edad_correcta(row, distancia: int):
    key = (row['Nivel'], row['Curso '])
    if key in _EDAD_REFERENCIA:
        edad_ref = _EDAD_REFERENCIA[key]
        try:
            edad_actual = int(row['Edad'])
            return edad_actual if abs(edad_actual - edad_ref) <= distancia else edad_ref
        except (ValueError, TypeError):
            return edad_ref
    try:
        return int(row['Edad'])
    except (ValueError, TypeError):
        return np.nan


def fix_columna_edad(dataframe: pd.DataFrame) -> pd.DataFrame:
    print('...arreglando datos de la columna edad...')
    dataframe['Edad_Correcta'] = dataframe.apply(
        _get_edad_correcta, axis=1, distancia=_DISTANCIA_MAXIMA
    )
    return dataframe
