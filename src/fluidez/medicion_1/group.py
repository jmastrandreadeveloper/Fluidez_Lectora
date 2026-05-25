import pandas as pd
from src.libs.agrupamiento.obtener_lista_cursos_normalizados import group_lista_cursos_normalizados
from src.libs.agrupamiento.contar_alumnos_por_escuela import contar_alumnos_por_escuela_group
from src.libs.agrupamiento.contar_alumnos_por_escuela_y_curso import contar_alumnos_por_escuela_y_curso_group
from src.libs.fluidez.contar_por_escuela_y_desempeno import contar_alumnos_por_escuela_y_desempeno_group
from src.libs.fluidez.contar_por_escuela_curso_y_desempeno import contar_alumnos_por_escuela_curso_y_desempeno_group
from src.libs.fluidez.calcular_porcentaje_por_escuela_y_curso import calcular_porcentaje_desempeno_por_escuela_y_curso
from src.libs.fluidez.calcular_porcentaje_por_escuela import calcular_porcentaje_desempeno_por_escuela
from src.libs.io import utils as io
from src.libs.io.print_dataframe import print_dataframe as printDF


def group(
    df_fluidez: pd.DataFrame,
    _incluidos_SI: pd.DataFrame,
    _incluidos_NO: pd.DataFrame,
    _con_desempeno: pd.DataFrame,
    _sin_desempeno: pd.DataFrame,
    _menor_300: pd.DataFrame,
    _mayor_300: pd.DataFrame,
    _maxima_cant: pd.DataFrame,
    _df_escuelas: pd.DataFrame,
    año_mes: str = '2025_05'
) -> None:
    from src.paths import proc_fluidez, proc_fluidez_raiz

    nombre = df_fluidez.Name

    # Lista de cursos por escuela
    _lista_cursos = group_lista_cursos_normalizados(df_fluidez)
    io.guardar_dataframe_a_csv(_lista_cursos, proc_fluidez(año_mes, f'{nombre}_Escuela_ID_CURSO_NORMALIZADO_list.csv'))
    if _lista_cursos.size > 0:
        printDF('Lista de cursos normalizados por escuela -FL-', _lista_cursos)

    # Matrícula por escuela y curso (total)
    _por_escuela_y_curso = contar_alumnos_por_escuela_y_curso_group(df_fluidez)
    io.guardar_dataframe_a_csv(_por_escuela_y_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso.csv'))
    if _por_escuela_y_curso.size > 0:
        printDF('Cantidad de alumnos por escuela y curso -FL-', _por_escuela_y_curso)

    # Incluidos SI por escuela y curso
    _inc_SI_esc_curso = contar_alumnos_por_escuela_y_curso_group(_incluidos_SI)
    io.guardar_dataframe_a_csv(_inc_SI_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_incluidos_SI_por_escuela_y_curso.csv'))

    # Incluidos NO por escuela y curso
    _inc_NO_esc_curso = contar_alumnos_por_escuela_y_curso_group(_incluidos_NO)
    io.guardar_dataframe_a_csv(_inc_NO_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_incluidos_NO_por_escuela_y_curso.csv'))

    # Alumnos por escuela (con máxima cant. palabras)
    _por_escuela = contar_alumnos_por_escuela_group(_maxima_cant)
    io.guardar_dataframe_a_csv(_por_escuela, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela.csv'))
    if _por_escuela.size > 0:
        printDF('Cantidad de alumnos por escuela -FL-', _por_escuela)

    # Por escuela y desempeño
    _por_esc_desp = contar_alumnos_por_escuela_y_desempeno_group(_maxima_cant)
    io.guardar_dataframe_a_csv(_por_esc_desp, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_desempeño.csv'))
    if _por_esc_desp.size > 0:
        printDF('Cantidad de alumnos por escuela y desempeño -FL-', _por_esc_desp)

    # Por escuela, curso y desempeño
    _por_esc_curso_desp = contar_alumnos_por_escuela_curso_y_desempeno_group(_maxima_cant)
    io.guardar_dataframe_a_csv(_por_esc_curso_desp, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_curso_y_desempeño.csv'))
    if _por_esc_curso_desp.size > 0:
        printDF('Cantidad de alumnos por escuela, curso y desempeño -FL-', _por_esc_curso_desp)

    # Por escuela y curso (con máxima cant. palabras)
    _por_esc_curso_max = contar_alumnos_por_escuela_y_curso_group(_maxima_cant)
    io.guardar_dataframe_a_csv(_por_esc_curso_max, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso_con_MÁXIMA_cant_palabras.csv'))

    # Por escuela y curso (con y sin desempeño)
    _con_desp_esc_curso = contar_alumnos_por_escuela_y_curso_group(_con_desempeno)
    io.guardar_dataframe_a_csv(_con_desp_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso_con_DESEMPEÑO.csv'))

    _sin_desp_esc_curso = contar_alumnos_por_escuela_y_curso_group(_sin_desempeno)
    io.guardar_dataframe_a_csv(_sin_desp_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso_sin_DESEMPEÑO.csv'))

    _menor_esc_curso = contar_alumnos_por_escuela_y_curso_group(_menor_300)
    io.guardar_dataframe_a_csv(_menor_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso_menor_a_300_palabras.csv'))

    _mayor_esc_curso = contar_alumnos_por_escuela_y_curso_group(_mayor_300)
    io.guardar_dataframe_a_csv(_mayor_esc_curso, proc_fluidez(año_mes, f'{nombre}_cantidad_de_alumnos_por_escuela_y_curso_mayor_a_300_palabras.csv'))

    # Porcentajes de desempeño por escuela y curso
    [_pct_esc_curso, _pct_esc_curso_resumen] = calcular_porcentaje_desempeno_por_escuela_y_curso(
        _por_esc_curso_desp, _por_esc_curso_max
    )
    io.guardar_dataframe_a_csv(_pct_esc_curso, proc_fluidez(año_mes, f'{nombre}_calcular_porcentaje_desempeno_por_escuela_y_curso.csv'))
    io.guardar_dataframe_a_csv(_pct_esc_curso_resumen, proc_fluidez(año_mes, f'{nombre}_calcular_porcentaje_desempeno_por_escuela_y_curso_resumen.csv'))
    if _pct_esc_curso.size > 0:
        printDF('Porcentaje de desempeño por escuela y curso -FL-', _pct_esc_curso)

    # Porcentajes de desempeño por escuela
    [_pct_esc, _pct_esc_resumen] = calcular_porcentaje_desempeno_por_escuela(_por_esc_desp, _por_escuela)
    io.guardar_dataframe_a_csv(_pct_esc, proc_fluidez(año_mes, f'{nombre}_calcular_porcentaje_desempeno_por_escuela.csv'))
    io.guardar_dataframe_a_csv(_pct_esc_resumen, proc_fluidez_raiz(f'{nombre}_calcular_porcentaje_desempeno_por_escuela_resumen.csv'))
    if _pct_esc.size > 0:
        printDF('Porcentaje de desempeño por escuela -FL-', _pct_esc)

    return
