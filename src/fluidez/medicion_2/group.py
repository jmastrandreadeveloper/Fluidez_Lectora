# Segunda medición del año (noviembre/diciembre)
# El agrupamiento es equivalente al de medicion_1.
# Se completa cuando se disponga del informe de segunda medición.

from src.fluidez.medicion_1.group import group as group_medicion_1


def group(*args, año_mes: str = '2025_11', **kwargs):
    return group_medicion_1(*args, año_mes=año_mes, **kwargs)
