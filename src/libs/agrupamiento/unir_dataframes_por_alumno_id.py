import pandas as pd


def _forzar_tipos(df: pd.DataFrame, column_types: dict) -> pd.DataFrame:
    for col, dtype in column_types.items():
        if col in df.columns:
            try:
                df[col] = df[col].apply(lambda x: x if x == '-' else dtype(x) if pd.notna(x) else x)
            except Exception as e:
                print(f"Advertencia: no se pudo convertir '{col}' a {dtype}: {e}")
    return df


def unir_dataframes_por_alumno_id(
    diccionario_dataframes: dict,
    common_column: str,
    show_columns: list,
    column_types: dict
) -> pd.DataFrame:
    df_list = []
    for key, (df, rename_dict) in diccionario_dataframes.items():
        df = df.rename(columns=rename_dict)
        columnas_a_mantener = list(set([common_column] + show_columns))
        if all(col in df.columns for col in columnas_a_mantener):
            df = df[columnas_a_mantener]
        df_list.append(df)

    df_base = df_list[-1].copy()
    for df in df_list[:-1]:
        df_base = df_base.merge(df, on=common_column, how='left', suffixes=('', '_dup'))

    df_base = df_base.loc[:, ~df_base.columns.str.endswith('_dup')]
    columnas_finales = [common_column] + [col for col in show_columns if col in df_base.columns]
    df_base = df_base[columnas_finales]

    for col in show_columns:
        if col not in df_base.columns:
            df_base[col] = '-'

    df_base = df_base.loc[:, ~df_base.columns.duplicated()]
    df_filled = df_base.applymap(lambda x: '-' if pd.isna(x) or x == '' else x)
    return _forzar_tipos(df_filled, column_types)
