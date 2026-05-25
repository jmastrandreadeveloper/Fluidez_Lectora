import json
import pandas as pd


def calcular_porcentaje_desempeno_por_escuela(df_desempeno: pd.DataFrame, df_matricula: pd.DataFrame):
    desempeno_orden = {'Avanzado': 1, 'Medio': 2, 'Básico': 3, 'Crítico': 4}

    df_merged = df_desempeno.merge(df_matricula, on='Escuela_ID', how='left')
    df_merged['porcentaje_desempeno'] = (
        df_merged['matricula_por_escuela_y_desempeño'] / df_merged['matricula_por_escuela'] * 100
    ).round(2)

    filas_faltantes = []
    for escuela, grupo in df_merged.groupby('Escuela_ID'):
        presentes = set(grupo['DESEMPEÑO'])
        matricula_total = grupo['matricula_por_escuela'].iloc[0]
        for d in desempeno_orden:
            if d not in presentes:
                filas_faltantes.append({
                    'Escuela_ID': escuela,
                    'DESEMPEÑO': d,
                    'matricula_por_escuela_y_desempeño': 0,
                    'matricula_por_escuela': matricula_total,
                    'porcentaje_desempeno': 0.0
                })

    df_merged = pd.concat([df_merged, pd.DataFrame(filas_faltantes)], ignore_index=True)
    df_merged['orden'] = df_merged['DESEMPEÑO'].map(desempeno_orden)
    df_merged = df_merged.sort_values(by=['Escuela_ID', 'orden']).drop(columns='orden')

    df_resumen = df_merged.groupby('Escuela_ID').apply(
        lambda x: json.dumps([
            {
                'DESEMPEÑO': row['DESEMPEÑO'],
                'matricula_por_escuela_y_desempeño': int(row['matricula_por_escuela_y_desempeño']),
                'matricula_por_escuela': int(row['matricula_por_escuela']),
                'porcentaje_desempeno': row['porcentaje_desempeno']
            } for _, row in x.iterrows()
        ], ensure_ascii=False)
    ).reset_index(name='matricula_por_escuela_json')

    return df_merged, df_resumen


def filtrar_desempeno_por_escuela(df: pd.DataFrame, escuela_id, output_format: str = 'dataframe'):
    df['Escuela_ID'] = df['Escuela_ID'].astype(str)
    df_filtrado = df[df['Escuela_ID'] == str(escuela_id)]
    if df_filtrado.empty:
        return pd.DataFrame(columns=df.columns) if output_format == 'dataframe' else json.dumps([], indent=4, ensure_ascii=False)
    if output_format == 'json':
        return json.dumps(df_filtrado.to_dict(orient='records'), indent=4, ensure_ascii=False)
    return df_filtrado
