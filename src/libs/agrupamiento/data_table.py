import pandas as pd


def _expand_columns(data_dict):
    """Replica columnas de cada DataFrame según el mapa de nombres indicado."""
    first_df = next(iter(data_dict.values()))[0].copy()
    result = {}
    for key, (df, column_map) in data_dict.items():
        df_copy = df.copy() if not df.empty else first_df.copy()
        for col, new_names in column_map.items():
            if col in df_copy.columns:
                for new_col in new_names:
                    df_copy[new_col] = df_copy[col]
        result[key] = df_copy
    return result


def _join_dataframes(data_dict, common_column):
    """Une todos los DataFrames por la columna en común (outer merge)."""
    dfs = []
    for df in data_dict.values():
        df = df.copy()
        df[common_column] = df[common_column].astype(str)
        dfs.append(df)
    merged = dfs[0]
    for i, df in enumerate(dfs[1:], start=1):
        merged = merged.merge(df, on=common_column, how='outer', suffixes=('', f'_dup{i}'))
    return merged


def _show_columns(df, show_columns, order_columns):
    """Filtra y ordena columnas; agrega con cero las que falten."""
    for col in show_columns:
        if col not in df.columns:
            df[col] = 0
    return df[order_columns] if order_columns else df[show_columns]


def _reorder_rows(df, order_dict):
    """Reordena filas según el orden categórico indicado en order_dict."""
    for column, order_list in order_dict.items():
        if column not in df.columns:
            raise KeyError(f"Columna '{column}' no existe en el DataFrame.")
        df = df.copy()
        df[column] = df[column].astype(str)
        order_str = list(dict.fromkeys(str(v) for v in order_list))
        df[column] = pd.Categorical(df[column], categories=order_str, ordered=True)
        df = df.sort_values(by=column).reset_index(drop=True)
    return df


def _apply_operations(df, operations_columns):
    """Agrega fila de totales según las operaciones indicadas (Total / sumar)."""
    df_copy = df.copy()
    col_total = next((c for c, op in operations_columns.items() if op == 'Total'), None)
    if not col_total:
        return df_copy
    total_row = {}
    for col in df.columns:
        if col == col_total:
            total_row[col] = 'Total'
        elif operations_columns.get(col) == 'sumar':
            total_row[col] = 0
        else:
            total_row[col] = ''
    df_copy = pd.concat([df_copy, pd.DataFrame([total_row])], ignore_index=True)
    for col, op in operations_columns.items():
        if op == 'sumar' and col in df_copy.columns:
            total_val = pd.to_numeric(df_copy[col], errors='coerce').sum()
            df_copy.loc[df_copy[col_total] == 'Total', col] = total_val
    return df_copy


def _rename_columns(df, rename_columns):
    """Renombra columnas según la lista de dicts proporcionada."""
    if not rename_columns:
        return df
    rename_dict = {}
    for mapping in rename_columns:
        rename_dict.update(mapping)
    return df.rename(columns=rename_dict)


def _enforce_types(df, column_types):
    """Fuerza los tipos de datos de las columnas indicadas."""
    for col, dtype in column_types.items():
        if col in df.columns:
            try:
                df[col] = df[col].astype(dtype)
            except (ValueError, TypeError):
                pass
    return df


def _show_total_row(df, show_total_row):
    if show_total_row:
        return df
    mask = ~(df == 'Total').any(axis=1)
    return df[mask].copy()


def _hide_zero_totals(df, hide_zero_totals):
    if not hide_zero_totals:
        return df
    totals = pd.to_numeric(df.iloc[-1], errors='coerce').fillna(0)
    zero_cols = totals[totals == 0].index.tolist()
    return df.drop(columns=zero_cols)


def _dividir(df):
    """Divide el DataFrame en cabecera (1ª fila), cuerpo (intermedias) y total (última)."""
    if df.empty or len(df) < 2:
        return df.iloc[:0], df, df.iloc[:0]
    return df.iloc[:1], df.iloc[1:-1], df.iloc[-1:]


def dataTable(data_dict, common_column, show_columns, order_columns, order_rows,
              operations_columns, column_types, rename_columns, show_total_row, hide_zero_totals):
    """
    Combina múltiples DataFrames, aplica filtros, ordenamientos y totales.

    Parámetros:
        data_dict: dict con estructura {clave: (DataFrame, {col: [nuevos_nombres]})}
        common_column: columna de unión entre DataFrames
        show_columns: columnas a mostrar
        order_columns: orden de las columnas
        order_rows: dict {col: [orden_de_filas]}
        operations_columns: dict {col: 'Total'|'sumar'}
        column_types: dict {col: tipo}
        rename_columns: lista de dicts de renombres
        show_total_row: bool
        hide_zero_totals: bool

    Retorna:
        (tabla_completa, cabecera, cuerpo, total)
    """
    expanded  = _expand_columns(data_dict)
    joined    = _join_dataframes(expanded, common_column)
    cleaned   = joined.fillna(0)
    filtered  = _show_columns(cleaned, show_columns, order_columns)
    reordered = _reorder_rows(filtered, order_rows)
    totalized = _apply_operations(reordered, operations_columns)
    renamed   = _rename_columns(totalized, rename_columns)
    typed     = _enforce_types(renamed, column_types)
    no_nan    = typed.dropna(how='any').reset_index(drop=True)
    final     = _show_total_row(no_nan, show_total_row)
    final     = _hide_zero_totals(final, hide_zero_totals)
    cabecera, cuerpo, total = _dividir(final)
    return final, cabecera, cuerpo, total
