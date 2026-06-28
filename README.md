# Reflexión Técnica

## 1. Uso de IA en el desarrollo del código
El código se desarrolló con el apoyo de un asistente de IA que propuso la estructura base del script, incluyendo funciones para seleccionar el archivo, validar fechas, parsear líneas y generar un resumen.

El asistente también sugirió reglas claras de validación, como considerar válidos los niveles `INFO`, `WARNING` y `ERROR`, aceptar fechas opcionales y contar como malformadas las líneas que carecen de severidad o mensaje.

## 2. Decisiones del estudiante
El estudiante decidió las siguientes partes clave:
- La forma exacta de representar el resultado del parseo como un diccionario con campos `valida`, `malformada`, `severidad`, `fecha_valida` y `mensaje`.
- Ignorar líneas vacías y no contarlas como eventos malformados.
- Mantener la validación de fecha estricta en el formato `YYYY-MM-DD` y aceptar solo fechas reales.
- Agregar comentarios explicativos en el script para documentar decisiones y mejorar la mantenibilidad.
- Crear archivos de prueba concretos para evidenciar el comportamiento correcto y las inconsistencias.

## 3. Ejemplo concreto de una sugerencia de IA que fue corregida
La IA inicialmente planteó un tratamiento ambiguo de las fechas opcionales: la línea se consideraría válida si no había fecha, pero no quedó claro si una fecha mal escrita debía invalidar o ignorar la línea.

El estudiante corrigió esta ambigüedad y definió la regla explícita: si la línea incluye un token con formato `YYYY-MM-DD` y ese token no corresponde a una fecha real, la línea se considera malformada.

Además, el estudiante decidió que el análisis debía continuar sobre todas las líneas y no detenerse ante la primera inconsistencia.

## 4. Aprendizajes sobre el uso de IA como herramienta
- La IA facilita generar una base de implementación rápida y una primera propuesta de diseño.
- No debe aceptarse automáticamente como definitiva: es necesario revisar y ajustar las decisiones según los requisitos del problema.
- La IA es útil para sugerir estructuras, pero el desarrollador debe validar casos borde y detallar decisiones de negocio.
- El valor real está en combinar la propuesta de la IA con el criterio humano para obtener un resultado correcto y comprensible.

## 5. Evidencia de pruebas
Se crearon dos archivos de prueba para verificar el comportamiento del script.

### 5.1 Archivo bien formado
Archivo: `archivo_bien_formado.txt`
Contenido:
- `[INFO] 2025-01-10 User logged in`
- `[WARNING] 2025-01-11 Password attempt failed`
- `[ERROR] 2025-01-12 Failed to connect to database`

Resultado esperado:
- Total de líneas procesadas: 3
- INFO: 1
- WARNING: 1
- ERROR: 1
- Líneas mal formateadas o incompletas: 0

Resultado obtenido:
- Total de líneas procesadas: 3
- INFO: 1
- WARNING: 1
- ERROR: 1
- Líneas mal formateadas o incompletas: 0

### 5.2 Archivo con errores e inconsistencias
Archivo: `archivo_con_errores.txt`
Contenido:
- `[INFO] 2025-13-01 User logged in`
- `[ERROR] 2025-01-32 Failed to connect`
- `[WARNING] Invalid password attempt`
- `[INFO] `
- `2025-01-10 Missing severity`

Resultado esperado:
- Total de líneas procesadas: 5
- INFO: 0
- WARNING: 1
- ERROR: 0
- Líneas mal formateadas o incompletas: 4

Resultado obtenido:
- Total de líneas procesadas: 5
- INFO: 0
- WARNING: 1
- ERROR: 0
- Líneas mal formateadas o incompletas: 4

## 6. Conclusión
La IA aportó una estructura inicial útil, pero la decisión final de definir reglas precisas y documentarlas formalmente fue del estudiante.
El proceso demostró que la IA funciona mejor como asistente para acelerar el desarrollo, mientras que el criterio técnico humano es necesario para asegurar que el software cumpla con los requisitos.

## 7. Documentación adicional
- Código documentado: `parse_events.py` contiene comentarios y docstrings que explican el comportamiento clave.
- Principios de desarrollo: ver `principios_slide.md`.
- Documentación de diseño y pruebas: directorio `sdd/`.
