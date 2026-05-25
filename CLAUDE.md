# Contexto del proyecto para Claude Code

## Qué es este proyecto
Refactor limpio del operativo Fluidez Lectora.
Procesa el nominal y los datos de fluidez lectora; genera CSVs procesados y reportes JSON por escuela.

## Arquitectura

```
Fluidez_Lectora/
├── src/
│   ├── __init__.py              # registra PROJECT_ROOT en sys.path
│   ├── paths.py                 # proc_nominal(año_mes, fn), proc_fluidez(año_mes, fn),
│   │                            # proc_fluidez_json(año_mes, fn)
│   ├── libs/
│   │   ├── io/utils.py          # cargar_csv, guardar_csv (encoding utf-8-sig)
│   │   ├── agrupamiento/        # data_table, filtrar_por_escuela_y_curso, datos_institucionales, etc.
│   │   ├── fluidez/             # filtros, desempeno, calcular_porcentajes
│   │   └── limpieza/            # pipeline de limpieza de columnas
│   ├── nominal/                 # preprocessor.py + group.py
│   └── fluidez/
│       ├── medicion_1/          # preprocessor.py + group.py + reporte_json.py
│       └── medicion_2/          # preprocessor.py + group.py (sin reporte_json aún)
└── operativos/
    └── 2025/mes_05_mayo/
        ├── config.py            # AÑO_MES, rutas RAW, dicts; auto-crea carpetas al importar
        ├── main.py              # 4 etapas: nominal → fluidez → unión → JSON
        └── data/raw/            # nominal/ y fluidez/ van aquí (NO en git)
```

## Decisiones de diseño clave
- **`config.py` auto-crea las 5 carpetas** (2 raw + 2 processed + 1 json) al ser importado
- **`importlib.util`** para cargar config desde carpeta que empieza con dígito (`2025`)
- **Raw data co-ubicada** con el operativo; processed centralizado en `data/processed/`
- **Encoding `utf-8-sig`** en todos los CSVs para compatibilidad con Excel
- **Columna de curso**: `'Curso '` con espacio al final (así viene en los datos originales)
- **`AÑO_MES`**: string tipo `'2025_05'` para organizar carpetas de procesados

## Datos de entrada (van en data/raw/ — NO en git)
- `data/raw/nominal/` — CSV nominal de alumnos
- `data/raw/fluidez/` — CSV(s) de medición de fluidez lectora

## Cómo agregar un nuevo operativo (nueva medición)
1. Copiar `operativos/2025/mes_05_mayo/` con el nuevo nombre
2. Actualizar `AÑO_MES` en `config.py` (ej: `'2025_10'`)
3. Actualizar nombres de archivos CSV
4. Colocar CSVs en `data/raw/nominal/` y `data/raw/fluidez/`
5. Correr `python operativos/2025/mes_XX_XXXX/main.py`

## Pendientes conocidos
- Segunda medición: crear operativo siguiendo el patrón de `mes_05_mayo`
- Módulo de comparación M1 vs M2 (evolución por alumno y escuela)
- Reporte PDF por escuela (equivalente al de Matemática)
- Ver `mejoras.md` para lista completa de pendientes y sugerencias
