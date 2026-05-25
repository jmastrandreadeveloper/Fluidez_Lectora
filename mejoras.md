# Mejoras, Sugerencias y Pendientes — Proyecto Fluidez Lectora

---

## Mejoras logradas (vs. proyecto original)

| Área | Original | Refactor nuevo |
|------|----------|----------------|
| Estructura | Scripts sueltos por medición, sin separación clara | Paquete con `src/fluidez/medicion_1/` separado por medición |
| Config | Variables dispersas en múltiples archivos | `config.py` por operativo; auto-configura carpetas y rutas al importar |
| Rutas | Relativas y hardcodeadas en cada script | `src/paths.py` centraliza todo; funciones `proc_fluidez(año_mes, fn)` |
| Reportes | Exportación solo CSV | JSON por escuela adicional (`reporte_json.py`) con estructura anidada |
| Nominal | Procesamiento manual sin pipeline claro | `src/nominal/preprocessor.py` con pipeline limpio |
| I/O | `pd.read_csv` directo con encoding variable | `cargar_csv` / `guardar_csv` con encoding consistente (utf-8-sig) |
| Rutas raw | Absolutas o relativas al script | Raw data co-ubicada con operativo; processed centralizado |

---

## Sugerencias inmediatas

- Crear el operativo de **segunda medición** copiando `operativos/2025/mes_05_mayo/` con el nuevo `AÑO_MES`
- Agregar campo `"medicion": 1` (o `2`) en el JSON de reporte para poder distinguirlos al comparar
- Verificar que el JSON generado tenga todos los campos necesarios para alimentar futuros reportes PDF

---

## Cosas a mejorar en revisiones futuras

- [ ] Módulo de comparación M1 vs M2: calcular evolución por alumno y por escuela entre mediciones
- [ ] Reporte PDF por escuela con gráficos de desempeño lector (equivalente al de Matemática)
- [ ] Validación cruzada nominal-fluidez: detectar alumnos presentes en uno pero no en el otro
- [ ] Agregar `logging` en lugar de `print()` para control de verbosidad
- [ ] Tests unitarios para los cálculos de porcentajes de desempeño lector
- [ ] Separar ETAPA 1 (nominal) de ETAPA 2 (fluidez) con flags de CLI
- [ ] Validación de CSVs al inicio (columnas requeridas, tipos) para fallar con error claro

---

## Patrón de arquitectura del proyecto

- `config.py` → auto-crea carpetas → sin setup manual al clonar
- `importlib.util` → carga config desde carpeta que empieza con dígito (`2025`)
- Raw data co-ubicada con el operativo: `operativos/2025/mes_05_mayo/data/raw/`
- Processed centralizado: `data/processed/{nominal|fluidez}/{AÑO_MES}/`
- `src/__init__.py` → registra PROJECT_ROOT en sys.path
- Encoding `utf-8-sig` en todos los CSVs para compatibilidad con Excel
- Columna de curso: `'Curso '` (con espacio al final — así viene en los datos originales)

---

## Cómo agregar un nuevo operativo (nueva medición)

1. Copiar la carpeta `operativos/2025/mes_05_mayo/` con el nombre del nuevo mes
2. Actualizar `AÑO_MES` en `config.py` (ej: `'2025_10'`)
3. Actualizar los nombres de archivos CSV en `config.py`
4. Colocar los CSVs nuevos en `data/raw/nominal/` y `data/raw/fluidez/`
5. Correr `python operativos/2025/mes_XX_XXXX/main.py`
