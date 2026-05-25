"""
Punto de entrada: Primera Medición de Fluidez Lectora - Mayo 2025

Pasos:
  1. Procesar el nominal (limpieza + agrupamiento)
  2. Procesar cada operativo de Fluidez Lectora (limpieza + agrupamiento)
  3. Unir los tres operativos para comparación longitudinal
"""
import os
import sys

# Agregar la raíz del proyecto al path para que todos los imports funcionen
_PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

import src  # activa el __init__.py que registra el path
import src.paths as paths
from src.libs.io import utils as io

from src.nominal.preprocessor import process as processNominal
from src.nominal.group import group as groupNominal

from src.fluidez.medicion_1.preprocessor import (
    process as processFL,
    unir_mediciones_con_desempeno,
    unir_mediciones_incluidos_SI,
)
from src.fluidez.medicion_1.group import group as groupFL
from src.fluidez.medicion_1.reporte_json import generar_reportes_json

# El nombre de carpeta '2025' comienza con dígito y no es importable directamente.
# Se carga el config desde la misma carpeta del main.py.
import importlib.util as _ilu
_cfg_path = os.path.join(os.path.dirname(__file__), 'config.py')
_spec = _ilu.spec_from_file_location('config', _cfg_path)
cfg = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(cfg)


def procesar_nominal():
    filepath = os.path.join(cfg.RAW_NOMINAL, cfg.NOMINAL['archivo'])
    df = io.cargar_csv(filepath)
    df.Name = cfg.NOMINAL['nombre']

    [df_processed, df_escuelas, df_institucional, df_supervisiones] = processNominal(df, cfg.AÑO_MES)

    groupNominal(df, df_processed, df_escuelas, df_institucional, df_supervisiones, cfg.AÑO_MES)


def procesar_fluidez():
    for clave, info in cfg.FL_OPERATIVOS.items():
        filepath = os.path.join(cfg.RAW_FLUIDEZ, info['archivo'])
        df = io.cargar_csv(filepath)
        df.Name = info['nombre']

        [df_, inc_SI, inc_NO, con_desp, sin_desp, menor_300, mayor_300, max_pal, df_esc] = processFL(df, cfg.AÑO_MES)
        df_.Name = info['nombre']

        groupFL(df_, inc_SI, inc_NO, con_desp, sin_desp, menor_300, mayor_300, max_pal, df_esc, cfg.AÑO_MES)


if __name__ == '__main__':
    # ETAPA 1: Nominal
    print('=' * 60)
    print('ETAPA 1 - Procesando Nominal')
    print('=' * 60)
    procesar_nominal()

    # ETAPA 2: Fluidez Lectora (cada operativo)
    print('=' * 60)
    print('ETAPA 2 - Procesando operativos de Fluidez Lectora')
    print('=' * 60)
    procesar_fluidez()

    # ETAPA 3: Unión de operativos para comparación longitudinal
    print('=' * 60)
    print('ETAPA 3 - Uniendo operativos (comparación longitudinal)')
    print('=' * 60)
    unir_mediciones_con_desempeno(cfg.UNION_CON_DESEMPEÑO, cfg.AÑO_MES)
    unir_mediciones_incluidos_SI(cfg.UNION_INCLUIDOS_SI, cfg.AÑO_MES)

    # ETAPA 4: Generación de JSONs por escuela (insumo para los PDFs)
    print('=' * 60)
    print('ETAPA 4 - Generando reportes JSON por escuela')
    print('=' * 60)
    generar_reportes_json(cfg, cfg.AÑO_MES)

    print('=' * 60)
    print('Proceso completado.')
    print('=' * 60)
