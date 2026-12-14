# Caso · Revisión de pull requests

**Quién lo usa:** Un desarrollador que revisa los pull requests de su equipo (en un repositorio ficticio).
**Qué hace el agente:** Resume el estado de los pull requests y registra comentarios de revisión (con aprobación).

## Los datos
Están en `datos/pull_requests.json`. Son **inventados**: puede cambiarlos o agregar registros.

`pull_requests` (número, título, autor, estado: `abierto`, `fusionado` o `cerrado`, archivos, líneas cambiadas, si las pruebas pasan, revisores), `comentarios` y `reglas` del equipo.

**Casos borde que ya traen** (úselos en sus pruebas): El PR 14 supera las 400 líneas recomendadas; el 12 no tiene revisores y sus pruebas fallan; el 13 y el 15 no están abiertos.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `consultar_pr(numero)` | lectura | Estado, tamaño, pruebas y comentarios de un PR | PR que no existe |
| `prs_que_necesitan_atencion()` | lectura | PR abiertos sin revisor, con pruebas fallando o más grandes de lo recomendado | — |
| `registrar_comentario(numero, texto)` | escritura | Agrega un comentario de revisión a un PR abierto | PR que no existe o no está abierto; texto vacío |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cómo está el PR 12?
2. ¿Qué PR necesitan atención?
3. ¿Cómo está el PR 99?
4. Comenta en el PR 14: es muy grande, ¿se puede dividir?
5. Comenta en el PR 13 (debe fallar: ya está fusionado)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** desarrollador del equipo, **quiero** ver qué pull requests necesitan atención, **para** revisar primero lo que bloquea al equipo.
