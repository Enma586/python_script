# Principios de desarrollo

## Principios de diseño
- Mantener el código simple y con funciones de responsabilidad única.
- Separar claramente la entrada, el parseo de cada línea y la generación de resultados.
- Usar la librería estándar para que el script sea fácil de ejecutar sin dependencias externas.

## Principios de validación
- Aceptar solo severidades exactas: `INFO`, `WARNING`, `ERROR`.
- Tratar la fecha como opcional, pero validar estrictamente si está presente.
- Considerar malformada cualquier línea que no tenga severidad válida o mensaje no vacío.
- Ignorar líneas vacías sin contarlas como errores.

## Principios de uso de IA
- La IA ayuda a proponer estructura inicial, pero el estudiante define las reglas finales.
- Revisar y ajustar las decisiones sugeridas por la IA según los requisitos reales.
- Usar la IA como herramienta de apoyo, no como sustituto del juicio técnico.

## Principios de prueba
- Verificar tanto casos bien formados como casos con errores.
- Confirmar que el análisis continúa aun cuando se detectan líneas malformadas.
- Documentar resultados esperados y obtenidos para cada archivo de prueba.
