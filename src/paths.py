import os

# Raíz del proyecto: carpeta que contiene a 'src/', 'data/', 'operativos/'
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Carpeta de datos procesados (centralizada en la raíz del proyecto)
DATA_PROCESSED = os.path.join(PROJECT_ROOT, 'data', 'processed')

# Sub-carpetas de datos procesados
PROC_NOMINAL  = os.path.join(DATA_PROCESSED, 'nominal')
PROC_FLUIDEZ  = os.path.join(DATA_PROCESSED, 'fluidez')



def proc_nominal(año_mes: str, filename: str) -> str:
    ruta = os.path.join(PROC_NOMINAL, año_mes)
    os.makedirs(ruta, exist_ok=True)
    return os.path.join(ruta, filename)

def proc_fluidez(año_mes: str, filename: str) -> str:
    ruta = os.path.join(PROC_FLUIDEZ, año_mes)
    os.makedirs(ruta, exist_ok=True)
    return os.path.join(ruta, filename)

def proc_fluidez_raiz(filename: str) -> str:
    os.makedirs(PROC_FLUIDEZ, exist_ok=True)
    return os.path.join(PROC_FLUIDEZ, filename)

def proc_fluidez_json(año_mes: str, filename: str) -> str:
    ruta = os.path.join(PROC_FLUIDEZ, año_mes, 'reportes_json')
    os.makedirs(ruta, exist_ok=True)
    return os.path.join(ruta, filename)
