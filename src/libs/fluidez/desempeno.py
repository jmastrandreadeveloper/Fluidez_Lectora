import pandas as pd


# Tabla de baremos por (Curso, Nivel) -> [(min, max, categoria)]
_BAREMOS = {
    ('2°', 'Primario'):              [(0, 15, 'Crítico'), (16, 45, 'Básico'),  (46, 70, 'Medio'),  (71, float('inf'), 'Avanzado')],
    ('3°', 'Primario'):              [(0, 30, 'Crítico'), (31, 60, 'Básico'),  (61, 90, 'Medio'),  (91, float('inf'), 'Avanzado')],
    ('4°', 'Primario'):              [(0, 45, 'Crítico'), (46, 75, 'Básico'),  (76, 110, 'Medio'), (111, float('inf'), 'Avanzado')],
    ('5°', 'Primario'):              [(0, 60, 'Crítico'), (61, 90, 'Básico'),  (91, 125, 'Medio'), (126, float('inf'), 'Avanzado')],
    ('6°', 'Primario'):              [(0, 75, 'Crítico'), (76, 105, 'Básico'), (106, 140, 'Medio'),(141, float('inf'), 'Avanzado')],
    ('7°', 'Primario'):              [(0, 85, 'Crítico'), (86, 115, 'Básico'), (116, 155, 'Medio'),(156, float('inf'), 'Avanzado')],
    ('1°', 'Secundario Orientado'):  [(0, 95, 'Crítico'), (96, 125, 'Básico'), (126, 165, 'Medio'),(166, float('inf'), 'Avanzado')],
    ('1°', 'Secundario Técnico'):    [(0, 95, 'Crítico'), (96, 125, 'Básico'), (126, 165, 'Medio'),(166, float('inf'), 'Avanzado')],
    ('2°', 'Secundario Orientado'):  [(0, 105, 'Crítico'),(106, 135, 'Básico'),(136, 170, 'Medio'),(171, float('inf'), 'Avanzado')],
    ('2°', 'Secundario Técnico'):    [(0, 105, 'Crítico'),(106, 135, 'Básico'),(136, 170, 'Medio'),(171, float('inf'), 'Avanzado')],
    ('3°', 'Secundario Orientado'):  [(0, 115, 'Crítico'),(116, 145, 'Básico'),(146, 175, 'Medio'),(176, float('inf'), 'Avanzado')],
    ('3°', 'Secundario Técnico'):    [(0, 115, 'Crítico'),(116, 145, 'Básico'),(146, 175, 'Medio'),(176, float('inf'), 'Avanzado')],
    ('4°', 'Secundario Orientado'):  [(0, 120, 'Crítico'),(121, 150, 'Básico'),(151, 180, 'Medio'),(181, float('inf'), 'Avanzado')],
    ('4°', 'Secundario Técnico'):    [(0, 120, 'Crítico'),(121, 150, 'Básico'),(151, 180, 'Medio'),(181, float('inf'), 'Avanzado')],
    ('5°', 'Secundario Orientado'):  [(0, 125, 'Crítico'),(126, 155, 'Básico'),(156, 185, 'Medio'),(186, float('inf'), 'Avanzado')],
    ('5°', 'Secundario Técnico'):    [(0, 125, 'Crítico'),(126, 155, 'Básico'),(156, 185, 'Medio'),(186, float('inf'), 'Avanzado')],
    ('6°', 'Secundario Orientado'):  [(0, 125, 'Crítico'),(126, 155, 'Básico'),(156, 185, 'Medio'),(186, float('inf'), 'Avanzado')],
    ('6°', 'Secundario Técnico'):    [(0, 125, 'Crítico'),(126, 155, 'Básico'),(156, 185, 'Medio'),(186, float('inf'), 'Avanzado')],
}
# Versiones bilingüe (mismo baremo que orientado/técnico del mismo año)
for _año in ['1', '2', '3', '4', '5', '6']:
    for _nivel_base, _nivel_bil in [
        ('Secundario Orientado', f'{_año}º Bilingüe'),
        ('Secundario Técnico',   f'{_año}º Bilingüe'),
    ]:
        _key_orig = (f'{_año}°', _nivel_base)
        _key_bil  = (f'{_año}º Bilingüe', _nivel_base)
        if _key_orig in _BAREMOS:
            _BAREMOS[_key_bil] = _BAREMOS[_key_orig]


def determinar_desempeno_por_fila(row) -> str:
    key = (row['CURSO_NORMALIZADO'], row['Nivel'])
    if key in _BAREMOS:
        for min_val, max_val, categoria in _BAREMOS[key]:
            if min_val <= row['Cantidad_de_palabras'] <= max_val:
                return categoria
    return None


def get_mejor_medicion_por_alumno(dataframe: pd.DataFrame) -> pd.DataFrame:
    def _to_int_or_dash(value):
        try:
            return int(value)
        except (ValueError, TypeError):
            return '-'

    df = dataframe.sort_values('Cant. palabras', ascending=False).drop_duplicates(['Alumno_ID']).sort_index()
    for col in ['Cant. palabras', 'Prosodia']:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna('-').apply(_to_int_or_dash)
    df_filtrado = df[df['Cant. palabras'].apply(lambda x: (isinstance(x, int) and x < 300) or x == '-')]
    return df_filtrado.sort_values(by='Cant. palabras', ascending=False).drop_duplicates(subset=['Alumno_ID'])
