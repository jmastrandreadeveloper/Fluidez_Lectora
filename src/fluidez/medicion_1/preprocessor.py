import pandas as pd
from src.libs.limpieza.drop_rows import drop_rows, drop_rows_advanced
from src.libs.limpieza.agregar_columna_Nivel_Unificado import agregar_columna_Nivel_Unificado
from src.libs.limpieza.reordenar_columnas import reordenar_columnas
from src.libs.limpieza.renombrar_columnas import renombrar_columnas
from src.libs.fluidez.filtros import (
    get_alumnos_incluidos_SI,
    get_alumnos_incluidos_NO,
    get_alumnos_con_DESEMPEÑO,
    get_alumnos_sin_DESEMPEÑO,
    get_alumnos_menor_300_palabras,
    get_alumnos_mayor_300_palabras,
)
from src.libs.fluidez.desempeno import get_mejor_medicion_por_alumno
from src.libs.agrupamiento.obtener_lista_escuelas import set_lista_escuelas
from src.libs.io import utils as io


def process(dataframe: pd.DataFrame, año_mes: str = '2025_05') -> list:
    from src.paths import proc_fluidez

    nombre = dataframe.Name
    print(f'Procesando FL medición 1: {nombre}')

    # Eliminar Grado Múltiple
    df = drop_rows(dataframe, 'CURSO_NORMALIZADO', 'Grado Múltiple')

    # Eliminar 1° Primario (no se evalúa en FL)
    condiciones = {
        'CURSO_NORMALIZADO': ('==', '1°'),
        'Nivel': ('in', ['Primario'])
    }
    df = drop_rows_advanced(df, condiciones, logic='AND')

    # Agregar Nivel_Unificado
    df = agregar_columna_Nivel_Unificado(df)

    # Renombrar columnas
    df = renombrar_columnas(df, {
        'Apellido_Alumno':  'Apellido',
        'Nombre_Alumno':    'Nombre',
        'CURSO_NORMALIZADO': 'Curso ',
        'Cantidad_de_palabras': 'Cant. palabras'
    })

    # Filtrar subconjuntos
    _incluidos_SI  = get_alumnos_incluidos_SI(df)
    _incluidos_NO  = get_alumnos_incluidos_NO(df)
    _con_desempeno = get_alumnos_con_DESEMPEÑO(_incluidos_NO)
    _sin_desempeno = get_alumnos_sin_DESEMPEÑO(_incluidos_NO)
    _menor_300     = get_alumnos_menor_300_palabras(_con_desempeno)
    _mayor_300     = get_alumnos_mayor_300_palabras(_con_desempeno)
    _maxima_cant   = get_mejor_medicion_por_alumno(_menor_300)

    # Reordenar columnas del dataframe principal
    _maxima_cant = reordenar_columnas(_maxima_cant, [
        'Alumno_ID', 'DNI', 'DESEMPEÑO', 'Operativo', 'Fluidez_ID',
        'f_a.fluidez_escuela_id', 'Persona_ID', 'Apellido', 'Nombre', 'Sexo',
        'Fecha_Nacimiento', 'Edad', 'Curso ', 'Curso_ID', 'División', 'División_ID',
        'Alumno_División', 'Ausente', 'Cant. palabras', 'Prosodia', 'Incluido',
        'Turno', 'Modalidad', 'Nivel_ID', 'Nivel', 'Nivel_Unificado', 'Gestión',
        'Supervisión', 'Escuela_ID', 'CUE', 'subcue', 'Número_escuela',
        'Nombre_Escuela', 'Departamento', 'Localidad', 'zona', 'Regional',
        'ciclo_lectivo', 'separador'
    ])

    _df_escuelas = set_lista_escuelas(_maxima_cant, nombre)

    # Guardar todos los subconjuntos
    io.guardar_dataframe_a_csv(df,              proc_fluidez(año_mes, f'{nombre}_dataframe.csv'))
    io.guardar_dataframe_a_csv(_incluidos_SI,   proc_fluidez(año_mes, f'{nombre}_alumnos_incluidos_SI.csv'))
    io.guardar_dataframe_a_csv(_incluidos_NO,   proc_fluidez(año_mes, f'{nombre}_alumnos_incluidos_NO.csv'))
    io.guardar_dataframe_a_csv(_con_desempeno,  proc_fluidez(año_mes, f'{nombre}_alumnos_con_DESEMPEÑO.csv'))
    io.guardar_dataframe_a_csv(_sin_desempeno,  proc_fluidez(año_mes, f'{nombre}_alumnos_sin_DESEMPEÑO.csv'))
    io.guardar_dataframe_a_csv(_menor_300,      proc_fluidez(año_mes, f'{nombre}_alumnos_menor_a_300_palabras.csv'))
    io.guardar_dataframe_a_csv(_mayor_300,      proc_fluidez(año_mes, f'{nombre}_alumnos_mayor_a_300_palabras.csv'))
    io.guardar_dataframe_a_csv(_maxima_cant,    proc_fluidez(año_mes, f'{nombre}_alumnos_con_MÁXIMA_cant_palabras.csv'))
    io.guardar_dataframe_a_csv(_df_escuelas,    proc_fluidez(año_mes, f'{nombre}_df_Escuela_ID_FL.csv'))

    return [df, _incluidos_SI, _incluidos_NO, _con_desempeno, _sin_desempeno,
            _menor_300, _mayor_300, _maxima_cant, _df_escuelas]


def unir_mediciones_con_desempeno(config_union: dict, año_mes: str = '2025_05') -> None:
    from src.paths import proc_fluidez, proc_fluidez_raiz
    from src.libs.agrupamiento.unir_dataframes_por_alumno_id import unir_dataframes_por_alumno_id

    data_dict = {}
    for clave, (archivo, rename_dict) in config_union.items():
        df = io.cargar_csv(proc_fluidez(año_mes, archivo.lstrip('/')))
        data_dict[clave] = (df, rename_dict)

    union = unir_dataframes_por_alumno_id(
        data_dict,
        common_column='Alumno_ID',
        show_columns=['Alumno_ID', 'DNI', 'Apellido', 'Nombre', 'Escuela_ID', 'Curso ', 'División',
                      'Cant. palabras 1° med. 2024', 'Cant. palabras 3° med. 2024',
                      'Cant. palabras 1° med. 2025', 'Desemp. prim. med. 2025'],
        column_types={
            'Alumno_ID': int, 'DNI': int, 'Apellido': str, 'Nombre': str,
            'Escuela_ID': int, 'Curso ': str, 'División': str,
            'Cant. palabras 1° med. 2024': int, 'Cant. palabras 3° med. 2024': int,
            'Cant. palabras 1° med. 2025': int, 'Desemp. prim. med. 2025': str
        }
    )
    io.guardar_dataframe_a_csv(union, proc_fluidez_raiz('_union_DFs_CON_DESEMPEÑO.csv'))


def unir_mediciones_incluidos_SI(config_union: dict, año_mes: str = '2025_05') -> None:
    from src.paths import proc_fluidez, proc_fluidez_raiz
    from src.libs.agrupamiento.unir_dataframes_por_alumno_id import unir_dataframes_por_alumno_id

    data_dict = {}
    for clave, (archivo, rename_dict) in config_union.items():
        df = io.cargar_csv(proc_fluidez(año_mes, archivo.lstrip('/')))
        data_dict[clave] = (df, rename_dict)

    union = unir_dataframes_por_alumno_id(
        data_dict,
        common_column='Alumno_ID',
        show_columns=['Alumno_ID', 'DNI', 'Apellido', 'Nombre', 'Escuela_ID', 'Curso ', 'División',
                      'Cant. palabras 1° med. 2024', 'Cant. palabras 3° med. 2024',
                      'Cant. palabras 1° med. 2025'],
        column_types={
            'Alumno_ID': int, 'DNI': int, 'Apellido': str, 'Nombre': str,
            'Escuela_ID': int, 'Curso ': str, 'División': str,
            'Cant. palabras 1° med. 2024': int, 'Cant. palabras 3° med. 2024': int,
            'Cant. palabras 1° med. 2025': int
        }
    )
    io.guardar_dataframe_a_csv(union, proc_fluidez(año_mes, '_union_DFs_INCLUIDOS_SI.csv'))
