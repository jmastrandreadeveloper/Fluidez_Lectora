"""
Generador de archivos JSON por escuela para el reporte de Fluidez Lectora.

Lee los CSVs procesados (output de preprocessor + group) y produce un JSON
por escuela con todos los datos necesarios para generar el PDF del informe.
"""
import json
from datetime import datetime

import pandas as pd

import src.paths as paths
from src.libs.io import utils as io
from src.libs.agrupamiento.data_table import dataTable
from src.libs.agrupamiento.filtrar_por_escuela_y_curso import filtrar_por_escuela_y_curso
from src.libs.agrupamiento.datos_institucionales import filtrar_datos_institucionales
from src.libs.agrupamiento.contar_alumnos_por_escuela_y_curso import (
    contar_alumnos_por_escuela_y_curso_filter,
)
from src.libs.agrupamiento.obtener_lista_cursos_normalizados import filter_lista_cursos_normalizados
from src.libs.agrupamiento.obtener_lista_escuelas import get_lista_escuelas
from src.libs.fluidez.contar_por_escuela_curso_y_desempeno import filtrar_alumnos_por_escuela_curso_y_desempeno


# ---------------------------------------------------------------------------
# Helpers internos
# ---------------------------------------------------------------------------

def _cargar(año_mes: str, filename: str) -> pd.DataFrame:
    return io.cargar_csv(paths.proc_fluidez(año_mes, filename))

def _cargar_nominal(año_mes: str, filename: str) -> pd.DataFrame:
    return io.cargar_csv(paths.proc_nominal(año_mes, filename))


def _tabla_resumen_por_curso(escuela_id, cursos_normalizados,
                              df_nominal_por_curso,
                              df_max_pal_por_curso,
                              df_mayor300_por_curso,
                              df_con_desp_por_curso,
                              df_sin_desp_por_curso,
                              df_inc_SI_por_curso) -> tuple:
    """
    Construye la tabla resumen de alumnos por curso usando dataTable.
    Retorna (tabla_df, total_row).
    """
    data_dict = {
        'Los_Cursos': (
            pd.DataFrame({
                'Escuela_ID': [escuela_id] * len(cursos_normalizados),
                'Curso ': cursos_normalizados,
                'matricula_por_escuela_y_curso': [0] * len(cursos_normalizados),
            }),
            {'matricula_por_escuela_y_curso': ['Curso ']},
        ),
        'Alumnos_por_curso': (
            pd.DataFrame(contar_alumnos_por_escuela_y_curso_filter(
                escuela_id, df_nominal_por_curso, True,
                ['Escuela_ID', 'Curso ', 'matricula_por_escuela_y_curso'], 'list'
            )),
            {'matricula_por_escuela_y_curso': ['Alumnos_por_curso']},
        ),
        'Alumnos_inconsistentes': (
            pd.DataFrame(contar_alumnos_por_escuela_y_curso_filter(
                escuela_id, df_mayor300_por_curso, True,
                ['Escuela_ID', 'Curso ', 'matricula_por_escuela_y_curso'], 'list'
            )),
            {'matricula_por_escuela_y_curso': ['Alumnos_inconsistentes']},
        ),
        'Alumnos_con_DESEMPEÑO': (
            pd.DataFrame(contar_alumnos_por_escuela_y_curso_filter(
                escuela_id, df_max_pal_por_curso, True,
                ['Escuela_ID', 'Curso ', 'matricula_por_escuela_y_curso'], 'list'
            )),
            {'matricula_por_escuela_y_curso': ['Alumnos_con_DESEMPEÑO']},
        ),
        'Alumnos_sin_DESEMPEÑO': (
            pd.DataFrame(contar_alumnos_por_escuela_y_curso_filter(
                escuela_id, df_sin_desp_por_curso, True,
                ['Escuela_ID', 'Curso ', 'matricula_por_escuela_y_curso'], 'list'
            )),
            {'matricula_por_escuela_y_curso': ['Alumnos_sin_DESEMPEÑO']},
        ),
        'Alumnos_incluidos_SI': (
            pd.DataFrame(contar_alumnos_por_escuela_y_curso_filter(
                escuela_id, df_inc_SI_por_curso, True,
                ['Escuela_ID', 'Curso ', 'matricula_por_escuela_y_curso'], 'list'
            )),
            {'matricula_por_escuela_y_curso': ['Alumnos_incluidos_SI']},
        ),
    }

    show_cols = ['Curso ', 'Alumnos_por_curso', 'Alumnos_inconsistentes',
                 'Alumnos_con_DESEMPEÑO', 'Alumnos_sin_DESEMPEÑO', 'Alumnos_incluidos_SI']

    tabla, _, _, total = dataTable(
        data_dict,
        common_column='Curso ',
        show_columns=show_cols,
        order_columns=show_cols,
        order_rows={'Curso ': cursos_normalizados},
        operations_columns={
            'Curso ': 'Total',
            'Alumnos_por_curso': 'sumar',
            'Alumnos_inconsistentes': 'sumar',
            'Alumnos_con_DESEMPEÑO': 'sumar',
            'Alumnos_sin_DESEMPEÑO': 'sumar',
            'Alumnos_incluidos_SI': 'sumar',
        },
        column_types={
            'Curso ': str,
            'Alumnos_por_curso': int,
            'Alumnos_inconsistentes': int,
            'Alumnos_con_DESEMPEÑO': int,
            'Alumnos_sin_DESEMPEÑO': int,
            'Alumnos_incluidos_SI': int,
        },
        rename_columns=[{
            'Curso ': 'Cursos',
            'Alumnos_por_curso': 'Alumnos por curso',
            'Alumnos_inconsistentes': 'Alumnos inconsistentes',
            'Alumnos_con_DESEMPEÑO': 'Alumnos con DESEMPEÑO',
            'Alumnos_sin_DESEMPEÑO': 'Alumnos sin DESEMPEÑO',
            'Alumnos_incluidos_SI': 'Alumnos incluidos SI',
        }],
        show_total_row=True,
        hide_zero_totals=True,
    )

    tabla = tabla.convert_dtypes()
    return tabla, total


def _datos_por_curso(escuela_id, curso,
                     df_desempeno_por_esc_curso,
                     df_pct_por_esc_curso,
                     df_max_pal,
                     df_con_desp,
                     df_inc_NO,
                     df_inc_SI,
                     df_mayor300,
                     df_sin_desp,
                     nombre_op) -> dict:
    """
    Construye el sub-diccionario de datos para un curso dentro de una escuela.
    """
    DESEMPENOS = ['Avanzado', 'Medio', 'Básico', 'Crítico']

    # Tabla de cantidades por desempeño para este curso
    cantidad_por_desp = filtrar_alumnos_por_escuela_curso_y_desempeno(
        escuela_id, df_desempeno_por_esc_curso, condiciones={'Curso ': curso}
    )

    # Tabla de porcentajes por desempeño para este curso
    pct_por_desp = filtrar_alumnos_por_escuela_curso_y_desempeno(
        escuela_id, df_pct_por_esc_curso, condiciones={'Curso ': curso}
    )

    # Listados de alumnos por tipo
    cols_alumnos = ['Alumno_ID', 'Apellido', 'Nombre', 'Curso ', 'División',
                    'Edad', 'Cant. palabras', 'DESEMPEÑO']

    listado_con_desp = filtrar_por_escuela_y_curso(
        df_con_desp, escuela_id, curso,
        columns=[c for c in cols_alumnos if c in df_con_desp.columns],
        orientacion='records'
    )
    listado_inc_SI = filtrar_por_escuela_y_curso(
        df_inc_SI, escuela_id, curso,
        columns=[c for c in cols_alumnos if c in df_inc_SI.columns],
        orientacion='records'
    )
    listado_inc_NO = filtrar_por_escuela_y_curso(
        df_inc_NO, escuela_id, curso,
        columns=[c for c in cols_alumnos if c in df_inc_NO.columns],
        orientacion='records'
    )
    listado_mayor300 = filtrar_por_escuela_y_curso(
        df_mayor300, escuela_id, curso,
        columns=[c for c in cols_alumnos if c in df_mayor300.columns],
        orientacion='records'
    )
    listado_sin_desp = filtrar_por_escuela_y_curso(
        df_sin_desp, escuela_id, curso,
        columns=[c for c in cols_alumnos if c in df_sin_desp.columns],
        orientacion='records'
    )

    # Listados con desempeño separados por nivel
    listado_por_nivel = {}
    for nivel in DESEMPENOS:
        listado_por_nivel[nivel] = filtrar_por_escuela_y_curso(
            df_con_desp, escuela_id, curso,
            condiciones={'DESEMPEÑO': nivel},
            columns=[c for c in cols_alumnos if c in df_con_desp.columns],
            orientacion='records'
        )

    hoy = datetime.now()
    return {
        f'Título_1_resultado_por_grado_curso': f'Resultados por curso: {curso}',
        f'Título_2_porcentaje_por_grado_curso': f'Porcentaje de estudiantes por nivel de desempeño — {curso}',
        f'Título_3_cantidad_por_grado_curso': f'Cantidad de estudiantes por nivel de desempeño — {curso}',
        'cantidad_de_estudiantes_del_curso_por_nivel_de_desempeño_según_medición': (
            cantidad_por_desp.to_dict(orient='records') if hasattr(cantidad_por_desp, 'to_dict') else cantidad_por_desp
        ),
        'porcentaje_de_estudiantes_del_curso_por_nivel_de_desempeño_según_medición': (
            pct_por_desp.to_dict(orient='records') if hasattr(pct_por_desp, 'to_dict') else pct_por_desp
        ),
        'Listado Alumnos con DESEMPEÑO': listado_por_nivel,
        'Listado Alumnos incluidos SI': listado_inc_SI,
        'Listado Alumnos incluidos NO': listado_inc_NO,
        'Listado Alumnos mayor 300 palabras': listado_mayor300,
        'Listado Alumnos sin DESEMPEÑO': listado_sin_desp,
    }


# ---------------------------------------------------------------------------
# Función principal
# ---------------------------------------------------------------------------

def generar_reportes_json(cfg, año_mes: str) -> None:
    """
    Genera un archivo JSON por escuela con todos los datos del reporte de FL.

    Lee los CSVs de data/processed/nominal/{año_mes}/ y data/processed/fluidez/{año_mes}/
    y guarda los JSONs en data/processed/fluidez/{año_mes}/reportes_json/.

    Parámetros:
        cfg: módulo config del operativo (debe tener OPERATIVO_ACTUAL, FL_OPERATIVOS, NOMINAL)
        año_mes: string tipo '2025_05'
    """
    nombre_nominal = cfg.NOMINAL['nombre']
    nombre_op_actual = cfg.FL_OPERATIVOS[cfg.OPERATIVO_ACTUAL]['nombre']

    # --- Cargar CSVs nominales ---
    df_lista_escuelas   = _cargar_nominal(año_mes, f'{nombre_nominal}_lista_escuelas.csv')
    df_institucional    = _cargar_nominal(año_mes, f'{nombre_nominal}_datos_institucionales.csv')
    df_cursos_nominal   = _cargar_nominal(año_mes, f'{nombre_nominal}_df_Escuela_ID_CURSO_NORMALIZADO_list.csv')
    df_nominal_por_curso = _cargar_nominal(año_mes, f'{nombre_nominal}_cantidad_de_alumnos_por_escuela_y_curso.csv')

    # --- Cargar CSVs del operativo actual ---
    df_cursos_op        = _cargar(año_mes, f'{nombre_op_actual}_Escuela_ID_CURSO_NORMALIZADO_list.csv')
    df_escuelas_op      = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela.csv')
    df_max_pal_por_curso = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela_y_curso_con_MÁXIMA_cant_palabras.csv')
    df_mayor300_por_curso = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela_y_curso_mayor_a_300_palabras.csv')
    df_con_desp_por_curso = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela_y_curso_con_DESEMPEÑO.csv')
    df_sin_desp_por_curso = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela_y_curso_sin_DESEMPEÑO.csv')
    df_inc_SI_por_curso   = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_incluidos_SI_por_escuela_y_curso.csv')

    df_desp_por_esc_curso = _cargar(año_mes, f'{nombre_op_actual}_cantidad_de_alumnos_por_escuela_curso_y_desempeño.csv')
    df_pct_por_esc_curso  = _cargar(año_mes, f'{nombre_op_actual}_calcular_porcentaje_desempeno_por_escuela_y_curso.csv')

    # Dataframes nominales de alumnos (sin agrupar) — generados por el preprocessor
    df_max_pal    = _cargar(año_mes, f'{nombre_op_actual}_alumnos_con_MÁXIMA_cant_palabras.csv')
    df_con_desp   = _cargar(año_mes, f'{nombre_op_actual}_alumnos_con_DESEMPEÑO.csv')
    df_inc_NO     = _cargar(año_mes, f'{nombre_op_actual}_alumnos_incluidos_NO.csv')
    df_inc_SI     = _cargar(año_mes, f'{nombre_op_actual}_alumnos_incluidos_SI.csv')
    df_mayor300   = _cargar(año_mes, f'{nombre_op_actual}_alumnos_mayor_300.csv')
    df_sin_desp   = _cargar(año_mes, f'{nombre_op_actual}_alumnos_sin_desempeno.csv')

    # Lista de todas las escuelas y las que participaron en el operativo actual
    todas_escuelas = get_lista_escuelas(df_lista_escuelas, nombre_nominal)
    escuelas_op    = get_lista_escuelas(df_escuelas_op, nombre_op_actual)

    hoy = datetime.now()

    for escuela_id in todas_escuelas:
        print(f'  Generando JSON — Escuela_ID: {escuela_id}')
        datos_inst = filtrar_datos_institucionales(escuela_id, df_institucional)
        if datos_inst is None:
            print(f'  ⚠ Sin datos institucionales para Escuela_ID {escuela_id}, se omite.')
            continue

        dict_reporte = {
            escuela_id: {
                'Escuela_ID': escuela_id,
                'datos_institucionales': datos_inst,
            }
        }

        if escuela_id not in escuelas_op:
            # Escuela sin datos en el operativo actual
            dict_reporte[escuela_id]['mensaje'] = (
                'Sin datos registrados para este Operativo de Fluidez Lectora'
            )
        else:
            # Cursos del nominal y del operativo actual
            cursos_nominal = filter_lista_cursos_normalizados(escuela_id, df_cursos_nominal)
            cursos_op      = filter_lista_cursos_normalizados(escuela_id, df_cursos_op)

            # Si el nominal tiene menos cursos que el operativo, usamos el del operativo
            if len(cursos_nominal) < len(cursos_op):
                cursos_nominal = cursos_op
                dict_reporte[escuela_id]['aviso_grados_multiples'] = (
                    'Lista de cursos del nominal menor que la del operativo; se usa la del operativo.'
                )

            dict_reporte[escuela_id]['lista_de_CURSOS_NORMALIZADOS'] = cursos_nominal
            dict_reporte[escuela_id]['lista_de_CURSOS_NORMALIZADOS_con_datos'] = cursos_op

            dict_reporte[escuela_id]['Cantidad_de_estudiantes_censado_as'] = (
                f'Cantidad de estudiantes censado/as en su establecimiento '
                f'en primera medición {hoy.year}'
            )

            # Tabla resumen por curso
            tabla, total = _tabla_resumen_por_curso(
                escuela_id, cursos_nominal,
                df_nominal_por_curso, df_max_pal_por_curso,
                df_mayor300_por_curso, df_con_desp_por_curso,
                df_sin_desp_por_curso, df_inc_SI_por_curso
            )

            dict_reporte[escuela_id]['tabla_data_dict_totalidad_de_estudiantes_por_curso'] = (
                json.dumps(tabla.to_dict(orient='records'), indent=4, ensure_ascii=False)
            )

            # Porcentaje de carga
            alumnos_total    = pd.to_numeric(total.get('Alumnos por curso', 0), errors='coerce')
            alumnos_con_desp = pd.to_numeric(total.get('Alumnos con DESEMPEÑO', 0), errors='coerce')
            pct = round(float(alumnos_con_desp / alumnos_total * 100), 2) if alumnos_total else 0
            dict_reporte[escuela_id]['porcentaje_de_carga_registrada'] = (
                f'Este informe se realizó el {hoy.strftime("%d/%m/%Y")} '
                f'en base al {round(pct)} % de carga registrada en GEM.'
            )

            # Datos por curso
            for curso in cursos_op:
                dict_reporte[escuela_id][curso] = _datos_por_curso(
                    escuela_id, curso,
                    df_desp_por_esc_curso, df_pct_por_esc_curso,
                    df_max_pal, df_con_desp, df_inc_NO, df_inc_SI,
                    df_mayor300, df_sin_desp,
                    nombre_op_actual
                )

        # Guardar JSON
        num_escuela = datos_inst.get('Número', escuela_id)
        filename = f'{escuela_id}_{num_escuela}_Fluidez_Lectora_{año_mes}.json'
        ruta = paths.proc_fluidez_json(año_mes, filename)
        io.guardar_json(dict_reporte, ruta)
        print(f'    → Guardado: {ruta}')
