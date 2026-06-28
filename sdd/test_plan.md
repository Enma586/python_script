# Plan de Pruebas

## 1. Objetivo
Verificar que el script analiza correctamente los eventos y genera el resumen esperado.

## 2. Casos de prueba

### Caso 1: Archivo con eventos bien formateados
Contenido:
- `[INFO] 2025-01-10 User logged in`
- `[WARNING] 2025-01-11 Password attempt failed`
- `[ERROR] 2025-01-12 Failed to connect to database`

Resultado esperado:
- Total de líneas: 3
- INFO: 1
- WARNING: 1
- ERROR: 1
- Malformadas: 0

### Caso 2: Archivo con fecha inválida
Contenido:
- `[INFO] 2025-13-01 User logged in`
- `[ERROR] 2025-01-32 Failed to connect`
- `[WARNING] Invalid password attempt`

Resultado esperado:
- Total de líneas: 3
- INFO: 0
- WARNING: 1
- ERROR: 0
- Malformadas: 2

### Caso 3: Archivo con líneas incompletas
Contenido:
- `2025-01-10 Missing severity`
- `[INFO] `
- `[ERROR] 2025-01-10`
- `[WARNING] Usuario bloqueado`

Resultado esperado:
- Total de líneas: 4
- INFO: 0
- WARNING: 1
- ERROR: 0
- Malformadas: 3

### Caso 4: Archivo con líneas vacías y espacios
Contenido:
- `` (línea vacía)
- `   `
- `[INFO] 2025-01-10 User logged in`

Resultado esperado:
- Total de líneas: 1
- INFO: 1
- WARNING: 0
- ERROR: 0
- Malformadas: 0

### Caso 5: Archivo con severidad en minúsculas
Contenido:
- `[info] 2025-01-10 User logged in`
- `[Warning] 2025-01-11 Warning message`

Resultado esperado:
- Total de líneas: 2
- INFO: 0
- WARNING: 0
- ERROR: 0
- Malformadas: 2

## 3. Criterios de aceptación
- El script debe procesar el archivo completo incluso si hay líneas mal formateadas.
- El resumen debe reflejar correctamente la cantidad de eventos válidos y malformados.
- No debe lanzar excepciones por líneas mal formateadas.
- La salida debe ser comprensible en consola.

## 4. Verificación manual
1. Crear un archivo de prueba con los contenidos descritos.
2. Ejecutar `python3 parse_events.py`.
3. Ingresar la ruta del archivo cuando se solicite.
4. Comparar la salida con los resultados esperados.
