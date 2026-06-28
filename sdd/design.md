# Diseño del Sistema

## 1. Estructura general
El script estará dividido en funciones independientes con responsabilidades claras:

1. `seleccionar_archivo()`:
   - Solicita al usuario la ruta del archivo.
   - Valida que el archivo existe y es legible.
2. `procesar_archivo(ruta)`:
   - Abre el archivo.
   - Recorre cada línea y delega el parseo a `parsear_linea`.
   - Acumula estadísticas.
3. `parsear_linea(linea)`:
   - Identifica nivel de severidad.
   - Detecta y valida la fecha si está presente.
   - Extrae el mensaje.
   - Retorna un objeto o diccionario con el resultado.
4. `validar_fecha(fecha_str)`:
   - Verifica si la fecha está en formato `YYYY-MM-DD`.
   - Retorna `True` o `False`.
5. `generar_resumen(estadisticas)`:
   - Calcula totales.
   - Formatea la salida para consola.

## 2. Formato esperado de las líneas
Una línea puede aparecer en estas formas:
- `[INFO] 2025-01-10 User logged in`
- `[ERROR] 2025-01-10 Failed to connect to database`
- `[WARNING] Invalid password attempt`

Pasos de parseo:
1. Eliminar espacios iniciales y finales.
2. Extraer el nivel entre corchetes `[...]`.
3. Extraer la fecha si el siguiente token coincide con `YYYY-MM-DD`.
4. El resto se considera mensaje.

## 3. Definición de malformación
Una línea se considera malformada si:
- No contiene un nivel de severidad válido.
- No contiene un mensaje no vacío.
- Contiene una fecha presente pero inválida.

## 4. Decisiones de implementación
- `INFO`, `WARNING` y `ERROR` se consideran válidos solo en mayúsculas exactas.
- Las líneas vacías se ignoran.
- Si la línea tiene severidad y mensaje pero no fecha, se acepta como válida.
- El análisis continúa aun cuando se detectan líneas malformadas.

## 5. Manejo de errores y flujo
- Si el archivo no existe o no puede abrirse: mostrar error en consola y finalizar.
- Si una línea es malformada: incrementa contador de malformadas y continuar.
- Los resultados finales deben imprimirse en una tabla sencilla:
  - Total de líneas procesadas.
  - Conteo por severidad.
  - Cantidad de líneas mal formateadas.

## 6. Consideraciones adicionales
- El script será compatible con Python 3.8+.
- Se usará solo la librería estándar (`os`, `datetime`, `re`, `sys`).
- La salida debe ser clara y no demasiado verbosa.
