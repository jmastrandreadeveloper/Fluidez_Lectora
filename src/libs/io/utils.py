import os
import csv
import json
import pandas as pd
import numpy


def _quitar_retorno_de_columnas(dataframe: pd.DataFrame) -> pd.DataFrame:
    dataframe.columns = [c.replace('\r', '') for c in dataframe.columns]
    ultima_columna = dataframe.columns[-1]
    dataframe[ultima_columna] = dataframe[ultima_columna].apply(
        lambda x: x.replace('\r', '') if isinstance(x, str) else x
    )
    return dataframe


def cargar_csv(filepath: str, sep: str = ';', encoding: str = 'UTF-8') -> pd.DataFrame:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f'No se encontró el archivo: {filepath}')
    df = pd.read_csv(filepath, header=0, delimiter=sep, encoding=encoding, lineterminator='\n')
    return _quitar_retorno_de_columnas(df)


def guardar_dataframe_a_csv(dataframe: pd.DataFrame, filepath: str,
                             sep: str = ';', encoding: str = 'utf-8-sig') -> None:
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        df = _quitar_retorno_de_columnas(dataframe.copy())
        df.to_csv(filepath, sep=sep, encoding=encoding, index=False, header=True)

        with open(filepath, 'r', encoding=encoding) as f:
            lines = f.readlines()
        if lines and lines[-1].strip() == '':
            with open(filepath, 'w', encoding=encoding) as f:
                f.writelines(lines[:-1])

        print(f'..archivo guardado: {filepath}')
    except Exception as e:
        print(f'..error al guardar {filepath}: {e}')


def _default_converter(o):
    if isinstance(o, numpy.integer):
        return int(o)
    raise TypeError


def guardar_json(diccionario: dict, filepath: str) -> None:
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(diccionario, f, indent=4, ensure_ascii=False, default=_default_converter)
        print(f"Archivo JSON guardado: {filepath}")
    except Exception as e:
        print(f"Error al guardar JSON: {e}")


def cargar_json(filepath: str) -> dict:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"Archivo JSON cargado: {filepath}")
        return data
    except FileNotFoundError:
        print(f"Error: no existe {filepath}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error al decodificar JSON: {e}")
        return None
