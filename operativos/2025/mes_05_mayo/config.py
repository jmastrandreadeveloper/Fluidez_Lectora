# Configuración del operativo: Primera Medición de Fluidez Lectora - Mayo 2025
# Declarar acá los archivos de origen y los parámetros del operativo

AÑO_MES = '2025_05'

# Rutas de datos de origen: viven dentro de este operativo
import os as _os
import sys as _sys
_OPERATIVO_DIR = _os.path.dirname(_os.path.abspath(__file__))
RAW_NOMINAL = _os.path.join(_OPERATIVO_DIR, 'data', 'raw', 'nominal')
RAW_FLUIDEZ = _os.path.join(_OPERATIVO_DIR, 'data', 'raw', 'fluidez')

# Al cargar este config se crean automáticamente todas las carpetas necesarias
_PROJECT_ROOT = _os.path.abspath(_os.path.join(_OPERATIVO_DIR, '..', '..', '..'))
if _PROJECT_ROOT not in _sys.path:
    _sys.path.insert(0, _PROJECT_ROOT)
import src.paths as _paths
_os.makedirs(RAW_NOMINAL, exist_ok=True)
_os.makedirs(RAW_FLUIDEZ, exist_ok=True)
_paths.proc_nominal(AÑO_MES, '')
_paths.proc_fluidez(AÑO_MES, '')
_paths.proc_fluidez_json(AÑO_MES, '')
del _os, _sys, _paths, _PROJECT_ROOT, _OPERATIVO_DIR

# -----------------------------------------------------------------------------
# ARCHIVO NOMINAL
# Ruta relativa a data/raw/nominal/
# -----------------------------------------------------------------------------
NOMINAL = {
    'archivo': '_NOMINAL_AL_09_05_2025_PARA_FL_2025_ABRIL.csv',
    'nombre':  'df_nominal'
}

# -----------------------------------------------------------------------------
# OPERATIVO ACTUAL
# Clave de FL_OPERATIVOS que corresponde a la medición a reportar (la más reciente)
# -----------------------------------------------------------------------------
OPERATIVO_ACTUAL = 'abril_2025'

# -----------------------------------------------------------------------------
# ARCHIVOS DE FLUIDEZ LECTORA
# Ruta relativa a data/raw/fluidez/
# Se procesan en orden: operativo 1 (año anterior), operativo 2 (fin año anterior),
# operativo 3 (año actual)
# -----------------------------------------------------------------------------
FL_OPERATIVOS = {
    'mayo_2024': {
        'archivo': '_1-fixed-1636-27-05-2024-FLUIDEZ LECTORA NOMINAL_26_27_28_29_30_31.csv',
        'nombre':  'df_Fluidez_1'
    },
    'diciembre_2024': {
        'archivo': '_2-06-12-2024-FLUIDEZ LECTORA NOMINAL_34_35_36_37.csv',
        'nombre':  'df_Fluidez_2'
    },
    'abril_2025': {
        'archivo': '_3-fixed-FLUIDEZ_LECTORA_PRIMERA_MEDICIÓN_ABRIL_38_39_40_41_42_43_al_09_05_2025.csv',
        'nombre':  'df_Fluidez_3'
    }
}

# -----------------------------------------------------------------------------
# CONFIGURACIÓN PARA UNIR LOS TRES OPERATIVOS (alumnos con desempeño máximo)
# key: etiqueta descriptiva
# value: (nombre del archivo de máxima cant. palabras, dict de renombres de columnas)
# Los archivos se buscan en data/processed/fluidez/<AÑO_MES>/
# -----------------------------------------------------------------------------
UNION_CON_DESEMPEÑO = {
    'Primera_Medición_Año_Anterior': (
        'df_Fluidez_1_alumnos_con_MÁXIMA_cant_palabras.csv',
        {'Cant. palabras': 'Cant. palabras 1° med. 2024', 'DESEMPEÑO': 'Desemp. 1° med. 2024'}
    ),
    'Ultima_Medición_Año_Anterior': (
        'df_Fluidez_2_alumnos_con_MÁXIMA_cant_palabras.csv',
        {'Cant. palabras': 'Cant. palabras 3° med. 2024', 'DESEMPEÑO': 'Desemp. 3° med. 2024'}
    ),
    'Primera_Medición_Año_Actual': (
        'df_Fluidez_3_alumnos_con_MÁXIMA_cant_palabras.csv',
        {'Cant. palabras': 'Cant. palabras 1° med. 2025', 'DESEMPEÑO': 'Desemp. prim. med. 2025'}
    ),
}

# -----------------------------------------------------------------------------
# CONFIGURACIÓN PARA UNIR LOS TRES OPERATIVOS (alumnos incluidos SI)
# -----------------------------------------------------------------------------
UNION_INCLUIDOS_SI = {
    'Primera_Medición_Año_Anterior': (
        'df_Fluidez_1_alumnos_incluidos_SI.csv',
        {'Cant. de palabras': 'Cant. palabras 1° med. 2024'}
    ),
    'Ultima_Medición_Año_Anterior': (
        'df_Fluidez_2_alumnos_incluidos_SI.csv',
        {'Cant. palabras': 'Cant. palabras 3° med. 2024'}
    ),
    'Primera_Medición_Año_Actual': (
        'df_Fluidez_3_alumnos_incluidos_SI.csv',
        {'Cant. palabras': 'Cant. palabras 1° med. 2025'}
    ),
}
