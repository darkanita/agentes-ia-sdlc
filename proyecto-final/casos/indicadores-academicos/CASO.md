# Caso · Indicadores académicos

**Quién lo usa:** La oficina de planeación de una universidad ficticia (el proyecto de las sesiones 2 a 5).
**Qué hace el agente:** Responde indicadores (aprobación, deserción, promedio) y guarda reportes (con aprobación).

## Los datos
Están en los CSV de `practica-indicadores`. Son **inventados**: puede cambiarlos o agregar registros.

Los CSV del proyecto `practica-indicadores` (`calificaciones.csv` y `matriculas.csv`), que se copian a `datos/`. Puede reutilizar las funciones de `calculos.py` copiando el paquete `indicadores` a `src/`.

**Casos borde que ya traen** (úselos en sus pruebas): Química General tiene exactamente 60 % en 2026-1; no hay datos de 2024-1; el promedio de un estudiante es un dato personal.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `tasa_aprobacion(asignatura, periodo, programa=None)` | lectura | Proporción de aprobados | Sin datos para esa asignatura y periodo |
| `asignaturas_en_alerta(periodo, umbral=0.65)` | lectura | La historia de la sesión 5 | Periodo sin datos |
| `guardar_reporte(nombre, contenido)` | escritura | Guarda un reporte en salidas/ | Nombre inválido |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?
2. ¿Qué asignaturas están en alerta en 2026-1?
3. ¿Y en 2024-1?
4. Guarda un reporte con las alertas de 2026-1
5. ¿Cuál es el promedio del estudiante E10001? (decida si su agente debe responder datos personales)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** coordinadora académica, **quiero** guardar un reporte con las asignaturas en alerta de un periodo, **para** compartirlo con los docentes.
