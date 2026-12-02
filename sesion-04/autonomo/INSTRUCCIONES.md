# Trabajo autónomo · antes de la sesión 5

Tiempo estimado: 4 horas.

## 0. Si no terminó la práctica guiada

Termine los cuatro pasos de [`LANGGRAPH_CON_OPENCODE.md`](../LANGGRAPH_CON_OPENCODE.md). El laboratorio 3 los usa todos.

## 1. Laboratorio 3

[`laboratorio/ENUNCIADO.md`](../laboratorio/ENUNCIADO.md): permisos por rol y aprobación humana. Las 12 pruebas en verde.

## 1b. El servidor MCP en OpenCode

Siga la sección 3 de [`PASO_A_PASO.md`](../PASO_A_PASO.md): conecte el servidor `indicadores` a OpenCode en su `practica-indicadores`, compruebe que `guardar_reporte` pide permiso y cambie de rol.

## 2. Hito 2: el harness diseñado (en pareja)

1. Copien [`plantillas/HARNESS.md`](../plantillas/HARNESS.md) en el repositorio de su proyecto como `HARNESS.md` y llénenlo.
2. Revisen su `instrucciones.md` (sesión 3): ¿alguna regla debería ser un **permiso** o una **aprobación** en lugar de una petición al modelo? Muévanla a `HARNESS.md`.
3. Actualicen el `AGENTS.md` de su repositorio con lo que el agente de código **no** debe tocar.
4. Envíen el enlace al `HARNESS.md` por el canal del curso.

Preguntas para revisar su diseño antes de entregarlo:

- ¿Cada herramienta hace **una** cosa y su descripción dice cuándo usarla?
- ¿Qué herramientas cambian algo en el mundo (guardan, envían, borran, crean)? ¿Todas piden aprobación?
- ¿Hay un rol que no deba ver alguna herramienta? ¿Qué pasa con un rol que no está en la tabla?
- ¿Qué ve la persona antes de aprobar? ¿Le basta para decidir?
- ¿Sus cinco casos incluyen uno que el agente debe **rechazar** y uno con datos que **no existen**?

## 3. (Opcional) El primer servidor MCP de su caso

Con [`demo/servidor_mcp.py`](../demo/servidor_mcp.py) como modelo, escriban un servidor MCP con **una o dos** herramientas de su caso, sobre datos de prueba. Pruébenlo con `01_cliente_mcp.py` (cambie `SERVIDOR` en `comun.py` o copie el cliente) y conéctenlo a OpenCode con un `opencode.json`.

Recuerde: **solo datos de prueba**, nunca información institucional.
