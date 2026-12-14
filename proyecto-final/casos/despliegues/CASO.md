# Caso · Estado de servicios y despliegues

**Quién lo usa:** Una persona de operaciones (DevOps) de una empresa ficticia.
**Qué hace el agente:** Informa el estado de los servicios y solicita despliegues (con aprobación).

## Los datos
Están en `datos/servicios.json`. Son **inventados**: puede cambiarlos o agregar registros.

`servicios` (nombre, versión, estado: `operativo`, `degradado` o `caido`, ambiente, último despliegue), `versiones_disponibles` y `reglas` (días de congelamiento, ambientes válidos).

**Casos borde que ya traen** (úselos en sus pruebas): api-pagos tiene una versión distinta en pruebas y en producción; worker-correos está caído; el 24 y el 31 de diciembre están congelados.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `estado_servicio(nombre, ambiente='produccion')` | lectura | Versión y estado de un servicio en un ambiente | Servicio o ambiente que no existen |
| `servicios_con_problemas()` | lectura | Servicios degradados o caídos | — |
| `solicitar_despliegue(nombre, version, ambiente, fecha)` | escritura | Registra una solicitud de despliegue | Versión que no existe; día de congelamiento; ambiente inválido |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cómo está api-usuarios en producción?
2. ¿Qué servicios tienen problemas?
3. ¿Cómo está api-inventario?
4. Despliega api-usuarios 1.8.1 en producción el 2026-12-15
5. Despliega web-tienda 4.0.2 el 2026-12-24 (debe fallar: congelamiento)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** persona de operaciones, **quiero** solicitar el despliegue de una versión de un servicio, **para** dejar registro y evitar desplegar en días congelados.
