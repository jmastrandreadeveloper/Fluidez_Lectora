# Segunda medición del año (noviembre/diciembre)
# La lógica es similar a medicion_1 pero puede incorporar comparación con medición anterior.
# Se completa cuando se disponga del informe de segunda medición.

import pandas as pd
from src.fluidez.medicion_1.preprocessor import process as process_medicion_1


def process(dataframe: pd.DataFrame, año_mes: str = '2025_11') -> list:
    # La segunda medición comparte el mismo pipeline de limpieza que la primera.
    # Si hay diferencias específicas, se agregan aquí antes o después de llamar a medicion_1.
    return process_medicion_1(dataframe, año_mes)
