# Caso · Mesa de ayuda de TI

**Quién lo usa:** Un técnico de soporte de una empresa ficticia.
**Qué hace el agente:** Responde sobre el estado de los tickets y crea tickets nuevos (con aprobación).

## Los datos
Están en `datos/mesa_ayuda.json`. Son **inventados**: puede cambiarlos o agregar registros.

`tickets` (id, usuario, categoría, prioridad, estado: `abierto`, `en_progreso` o `cerrado`, descripción), `usuarios`, `categorias` y `prioridades` válidas.

**Casos borde que ya traen** (úselos en sus pruebas): T-103 y T-107 están cerrados (no cuentan como abiertos); U05 no tiene tickets abiertos.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `consultar_ticket(id)` | lectura | Estado, prioridad y descripción de un ticket | Ticket que no existe |
| `tickets_abiertos(usuario=None)` | lectura | Tickets abiertos o en progreso, opcionalmente de un usuario | Usuario que no existe |
| `crear_ticket(usuario, categoria, prioridad, descripcion)` | escritura | Crea un ticket abierto y devuelve su id | Usuario, categoría o prioridad inválidos; descripción vacía |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cómo va el ticket T-102?
2. ¿Qué tickets abiertos tiene U01?
3. ¿Cómo va el ticket T-999?
4. Crea un ticket para U04: el monitor parpadea, prioridad media, categoría hardware
5. Crea un ticket (debe preguntar: ¿para quién? ¿de qué?)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** técnico de soporte, **quiero** crear un ticket con usuario, categoría, prioridad y descripción, **para** registrar los problemas que me reportan por teléfono sin perder ninguno.
