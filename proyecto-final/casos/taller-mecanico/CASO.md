# Caso · Agenda de un taller mecánico

**Quién lo usa:** La recepcionista de un taller mecánico ficticio.
**Qué hace el agente:** Consulta la disponibilidad de los mecánicos y agenda citas (con aprobación).

## Los datos
Están en `datos/taller.json`. Son **inventados**: puede cambiarlos o agregar registros.

`servicios` (código, nombre, duración en horas), `mecanicos` (id y servicios que hacen), `horario` del taller y `citas` ya agendadas (día, hora de inicio, mecánico, servicio, placa).

**Casos borde que ya traen** (úselos en sus pruebas): El diagnóstico eléctrico dura 3 horas: a las 15 terminaría a las 18, después del cierre; M2 está ocupado el lunes de 10 a 13.

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `consultar_disponibilidad(dia, servicio)` | lectura | Horas en que algún mecánico que hace ese servicio está libre ese día | Día o servicio que no existen |
| `citas_del_dia(dia)` | lectura | Las citas agendadas un día | Día que no existe |
| `agendar_cita(dia, hora, servicio, placa)` | escritura | Agenda la cita con un mecánico libre que haga el servicio | Hora fuera del horario; nadie libre; la cita terminaría después del cierre |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Qué horas hay libres el lunes para revisión de frenos?
2. ¿Qué citas hay el martes?
3. ¿Hay disponibilidad el domingo?
4. Agenda un cambio de aceite el jueves a las 9 para la placa DEF555
5. Agenda un diagnóstico eléctrico el viernes a las 15 (debe fallar: termina después del cierre)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** recepcionista del taller, **quiero** agendar una cita para un servicio, día y hora, **para** no tener que revisar a mano qué mecánico está libre.
