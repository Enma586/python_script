# Requerimientos del Sistema

## 1. Objetivo
Desarrollar un script en Python que lea un archivo de texto seleccionado por el usuario, analice cada línea como un evento de log y muestre un resumen claro en consola.

## 2. Requerimientos funcionales
1. El script debe permitir al usuario seleccionar un archivo de texto para analizar.
2. Cada línea del archivo representa un evento.
3. Una línea puede contener:
   - Nivel de severidad: `INFO`, `WARNING` o `ERROR`.
   - Mensaje descriptivo.
   - Marca de tiempo opcional.
4. El script debe identificar para cada línea:
   - Nivel de severidad.
   - Si la línea incluye una fecha válida.
5. El resumen final debe incluir:
   - Total de líneas leídas.
   - Cantidad de eventos por tipo (`INFO`, `WARNING`, `ERROR`).
   - Cantidad de líneas mal formateadas o incompletas.
6. El resultado debe mostrarse de forma clara y legible en la consola.

## 3. Reglas de validación
- Una línea es válida si tiene:
  - Un nivel de severidad válido.
  - Un mensaje no vacío.
- La fecha es opcional.
- Si hay una fecha, debe validarse con formato `YYYY-MM-DD`.
- Si la línea tiene un nivel válido y mensaje, pero la fecha es inválida, se considera línea mal formateada.
- Si falta el nivel de severidad o el mensaje, se considera línea mal formateada.

## 4. Decisiones explícitas
- Líneas mal formateadas: se cuentan como errores de formato, se incluyen en el total procesado y no detienen el análisis.
- Falta de información:
  - Si falta fecha: se acepta si existen severidad y mensaje.
  - Si falta severidad o mensaje: se considera línea mal formateada.
- Estructura del código: el script debe tener funciones claras para leer archivo, parsear línea, validar fecha y generar reporte.
- Manejo de casos borde:
  - Líneas vacías o solo espacios: serán ignoradas y no contarán como evento válido.
  - Niveles de severidad en mayúsculas diferentes a `INFO`, `WARNING`, `ERROR`: se consideran inválidos.
  - Mensajes con varias palabras y espacios adicionales: se aceptan si la severidad es válida.
  - Formatos de fecha distintos a `YYYY-MM-DD`: se consideran inválidos cuando la fecha está presente.

## 5. Entregables
- `requirements.md`
- `design.md`
- `test_plan.md`
- `parse_events.py`
