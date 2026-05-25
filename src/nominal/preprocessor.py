import pandas as pd
from src.libs.limpieza.conservar_filas import conservar_filas
from src.libs.limpieza.renombrar_columnas import renombrar_columnas
from src.libs.limpieza.fix_columna_edad import fix_columna_edad
from src.libs.limpieza.fix_columna_subcue import fix_columna_subcue
from src.libs.limpieza.agregar_columna_Nivel_Unificado import agregar_columna_Nivel_Unificado
from src.libs.limpieza.reordenar_columnas import reordenar_columnas
from src.libs.limpieza.drop_rows import drop_rows
from src.libs.limpieza.ordenar_df_por_columna import ordenar_df_por_columna
from src.libs.limpieza.reemplazar_guion_por_cero import reemplazar_guion_por_cero
from src.libs.limpieza.processDivisiones import remapear_divisiones_por_escuela_curso
from src.libs.limpieza.generar_diccionario_divisiones import generar_diccionario_divisiones
from src.libs.limpieza.quitar_columnas import quitar_columnas
from src.libs.agrupamiento.obtener_lista_escuelas import set_lista_escuelas
from src.libs.agrupamiento.obtener_lista_supervisiones import set_lista_supervisiones
from src.libs.io import utils as io


def process(dataframe: pd.DataFrame, año_mes: str = '2025_05') -> list:
    from src.paths import proc_nominal, proc_fluidez_raiz
    import src.paths as paths

    nombre = dataframe.Name
    print(f'Procesando nominal: {nombre}')

    # Conservar solo los grados de interés
    df1 = conservar_filas(dataframe, 'CURSO_NORMALIZADO', ['1°', '2°', '3°', '4°', '5°', '6°', '7°'])

    # Renombrar columnas
    df1 = renombrar_columnas(df1, {
        'Apellido_Alumno ': 'Apellido',
        'Nombre_Alumno ':   'Nombre',
        'CURSO_NORMALIZADO': 'Curso ',
        'Número_escuela':   'Número',
        'Nombre_Escuela':   'Escuela'
    })

    # Corregir edad y subcue
    df2 = fix_columna_edad(df1)
    df2 = reemplazar_guion_por_cero(df2, 'subcue')
    df2 = fix_columna_subcue(df2)

    # Agregar Nivel_Unificado
    df3 = agregar_columna_Nivel_Unificado(df2)

    # Remapear divisiones
    df4 = remapear_divisiones_por_escuela_curso(
        df3,
        col_escuela='Escuela_ID', col_curso='Curso ',
        col_division='División', col_division_id='División_ID'
    )
    dict_divisiones = generar_diccionario_divisiones(
        df4, col_escuela='Escuela_ID', col_curso='Curso ',
        col_division_id='División_ID', col_division='División'
    )

    # Reordenar columnas
    df_processed = reordenar_columnas(df4, [
        'ciclo_lectivo', 'Alumno_ID', 'Alumno_división', 'División_ID',
        'DNI', 'Apellido', 'Nombre', 'Sexo', 'Fecha_Nacimiento', 'Edad', 'Edad_Correcta',
        'Curso ', 'Curso', 'División', 'Turno', 'Modalidad', 'Nivel', 'Nivel_Unificado',
        'Gestión', 'Supervisión', 'Escuela_ID', 'CUE', 'subcue', 'Número', 'Anexo',
        'Número_Anexo', 'Escuela', 'Departamento', 'Localidad', 'zona', 'AMBITO', 'Regional'
    ])

    df_processed = drop_rows(df_processed, 'Escuela_ID', [0])
    df_processed = drop_rows(df_processed, 'Curso ', 'Grado Múltiple')
    df_processed = ordenar_df_por_columna(df_processed, 'Escuela_ID')

    # Guardar nominal procesado
    io.guardar_dataframe_a_csv(df_processed, proc_nominal(año_mes, f'{nombre}_df_nominal_processed.csv'))

    # Extraer datos institucionales
    df_institucional = quitar_columnas(df_processed, [
        'Alumno_división', 'DNI', 'Apellido', 'Nombre', 'Fecha_Nacimiento',
        'ciclo_lectivo', 'Alumno_ID', 'Sexo', 'Edad', 'Edad_Correcta',
        'Curso ', 'Curso', 'División', 'Turno', 'Modalidad', 'División_ID'
    ], dejar_filas_unicas=True)

    _df_escuelas = set_lista_escuelas(df_institucional, nombre)
    _df_supervisiones = set_lista_supervisiones(df_institucional, nombre)

    io.guardar_dataframe_a_csv(df_institucional,   proc_nominal(año_mes, f'{nombre}_df_nominal_datos_institucionales.csv'))
    io.guardar_dataframe_a_csv(_df_escuelas,       proc_nominal(año_mes, f'{nombre}_datos_institucionales_Escuela_ID.csv'))
    io.guardar_dataframe_a_csv(_df_supervisiones,  proc_nominal(año_mes, f'{nombre}_datos_institucionales_Lista_de_Supervisiones.csv'))

    # Guardar diccionario de divisiones
    io.guardar_json(
        {'escuela_id_curso_división_id': dict_divisiones},
        proc_nominal(año_mes, 'dict_escuela_id_curso_division_id.json')
    )

    return [df_processed, _df_escuelas, df_institucional, _df_supervisiones]
