import json
import pandas as pd


def calcular_porcentaje_desempeno_por_escuela_y_curso(df_desempeno: pd.DataFrame, df_matricula: pd.DataFrame):
    desempeno_orden = {'Avanzado': 1, 'Medio': 2, 'Básico': 3, 'Crítico': 4}

    df_merged = df_desempeno.merge(df_matricula, on=['Escuela_ID', 'Curso '], how='left')
    df_merged['porcentaje_desempeno'] = (
        df_merged['matricula_por_escuela_curso_y_desempeño'] /
        df_merged['matricula_por_escuela_y_curso'] * 100
    ).round(2)

    filas_faltantes = []
    for (escuela, curso), grupo in df_merged.groupby(['Escuela_ID', 'Curso ']):
        desempenos_presentes = set(grupo['DESEMPEÑO'])
        for desempeno in desempeno_orden:
            if desempeno not in desempenos_presentes:
                filas_faltantes.append({
                    'Escuela_ID': escuela,
                    'Curso ': curso,
                    'DESEMPEÑO': desempeno,
                    'matricula_por_escuela_curso_y_desempeño': 0,
                    'matricula_por_escuela_y_curso': grupo['matricula_por_escuela_y_curso'].iloc[0],
                    'porcentaje_desempeno': 0.00
                })

    df_merged = pd.concat([df_merged, pd.DataFrame(filas_faltantes)], ignore_index=True)
    df_merged['Curso_Orden'] = df_merged['Curso '].str.extract(r'(\d+)').astype(float)
    df_merged['Desempeno_Orden'] = df_merged['DESEMPEÑO'].map(desempeno_orden)
    df_merged = df_merged.sort_values(
        by=['Escuela_ID', 'Curso_Orden', 'Desempeno_Orden']
    ).drop(columns=['Curso_Orden', 'Desempeno_Orden'])

    df_resumen = df_merged.groupby('Escuela_ID').apply(
        lambda x: json.dumps([
            {
                'Curso': row['Curso '],
                'DESEMPEÑO': row['DESEMPEÑO'],
                'matricula_por_escuela_curso_y_desempeño': int(row['matricula_por_escuela_curso_y_desempeño']),
                'matricula_por_escuela_y_curso': int(row['matricula_por_escuela_y_curso']),
                'porcentaje_desempeno': row['porcentaje_desempeno']
            } for _, row in x.iterrows()
        ], ensure_ascii=False)
    ).reset_index(name='matricula_por_escuela_curso')

    return df_merged, df_resumen


def filtrar_desempeno_por_escuela_y_curso(df: pd.DataFrame, escuela_id, curso: str, output_format: str = 'dataframe'):
    df['Escuela_ID'] = df['Escuela_ID'].astype(str)
    df['Curso '] = df['Curso '].astype(str)
    df_filtrado = df[(df['Escuela_ID'] == str(escuela_id)) & (df['Curso '] == str(curso).strip())]
    if df_filtrado.empty:
        return pd.DataFrame(columns=df.columns) if output_format == 'dataframe' else json.dumps([], indent=4, ensure_ascii=False)
    if output_format == 'json':
        return json.dumps(df_filtrado.to_dict(orient='records'), indent=4, ensure_ascii=False)
    return df_filtrado
