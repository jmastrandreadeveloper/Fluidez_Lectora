import pandas as pd
from src.libs.agrupamiento.obtener_lista_cursos_normalizados import group_lista_cursos_normalizados
from src.libs.agrupamiento.contar_alumnos_por_escuela import contar_alumnos_por_escuela_group
from src.libs.agrupamiento.contar_alumnos_por_escuela_y_curso import contar_alumnos_por_escuela_y_curso_group
from src.libs.agrupamiento.datos_institucionales import agrupar_datos_institucionales
from src.libs.io import utils as io
from src.libs.io.print_dataframe import print_dataframe as printDF


def group(
    df_nominal: pd.DataFrame,
    df_nominal_processed: pd.DataFrame,
    _df_escuelas: pd.DataFrame,
    df_institucional: pd.DataFrame,
    _df_supervisiones: pd.DataFrame,
    año_mes: str = '2025_05'
) -> None:
    from src.paths import proc_nominal

    nombre = df_nominal.Name

    # Lista de escuelas e institucional (necesarios para reporte JSON)
    io.guardar_dataframe_a_csv(_df_escuelas, proc_nominal(año_mes, f'{nombre}_lista_escuelas.csv'))

    _institucional = agrupar_datos_institucionales(df_nominal_processed)
    io.guardar_dataframe_a_csv(_institucional, proc_nominal(año_mes, f'{nombre}_datos_institucionales.csv'))

    _lista_cursos = group_lista_cursos_normalizados(df_nominal_processed)
    io.guardar_dataframe_a_csv(_lista_cursos, proc_nominal(año_mes, f'{nombre}_df_Escuela_ID_CURSO_NORMALIZADO_list.csv'))
    if _lista_cursos.size > 0:
        printDF('Lista de cursos normalizados por escuela', _lista_cursos)

    _por_escuela = contar_alumnos_por_escuela_group(df_nominal_processed)
    io.guardar_dataframe_a_csv(_por_escuela, proc_nominal(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela.csv'))
    if _por_escuela.size > 0:
        printDF('Cantidad de alumnos por escuela', _por_escuela)

    _por_escuela_y_curso = contar_alumnos_por_escuela_y_curso_group(df_nominal_processed)
    io.guardar_dataframe_a_csv(_por_escuela_y_curso, proc_nominal(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso.csv'))
    if _por_escuela_y_curso.size > 0:
        printDF('Cantidad de alumnos por escuela y curso', _por_escuela_y_curso)

    return
