# Laboratorio 3 · Permisos por rol y aprobación humana

En la sesión 3 su agente aprendió a detenerse cuando se le acababan los pasos. Hoy le agrega dos controles del harness:

1. **Permisos por rol (RBAC):** antes de construir el agente, se decide qué herramientas puede tener según el rol de quien lo usa. Lo que no está permitido, no existe para el agente. **Se niega por defecto.**
2. **Aprobación humana:** durante la ejecución, si el agente va a usar una herramienta que **no** es de solo lectura, el grafo se **pausa** con `interrupt()` y espera a una persona.

No necesita red ni llave: las pruebas usan un LLM falso y tres herramientas falsas (`consultar` es de lectura, `guardar` es de escritura y `borrar` no declara nada).

## El grafo que va a construir

```mermaid
graph TD
    START([inicio]) --> modelo
    modelo -. no pide herramientas .-> END([fin])
    modelo -. solo pide herramientas de lectura .-> herramientas
    modelo -. pide alguna que no es de lectura .-> aprobar
    aprobar -. la persona aprueba .-> herramientas
    aprobar -. la persona rechaza .-> modelo
    herramientas --> modelo
```

## Qué hay que hacer

Abra `agente_seguro.py` y complete:

| TODO | Qué | Pista |
|---|---|---|
| 1 | `herramientas_del_rol`: solo las herramientas permitidas para el rol, en el mismo orden; rol desconocido → lista vacía | `politica.get(rol, set())` |
| 2 | La arista condicional `decidir`: `END`, `"aprobar"` o `"herramientas"` | `sensibles` ya está calculado |
| 3 | El nodo `aprobar`: `interrupt(...)` y, según la respuesta, `Command(goto=...)` | Compare con `nodo_aprobar` de `demo/03_aprobacion_humana.py` |
| 4 | Armar el grafo y compilarlo **con** `checkpointer=InMemorySaver()` | Sin checkpointer no se puede pausar |

```bash
python -m pytest sesion-04/laboratorio/tests -q
```

Empiece con 12 pruebas en rojo y termine con 12 en verde. Lea las pruebas: son la especificación. Las tres primeras solo necesitan el TODO 1.

## Tres ideas para entender antes de programar

- **`interrupt(valor)`** detiene el grafo y le entrega `valor` a quien lo ejecuta. Cuando se reanuda con `Command(resume=respuesta)`, el nodo **vuelve a empezar desde arriba** y esta vez `interrupt()` devuelve `respuesta`. Por eso, antes del `interrupt` no ponga nada que tenga efectos.
- **El checkpointer** guarda el estado del grafo en cada paso, identificado por un `thread_id`. Es lo que permite pausar hoy y seguir después, y que dos conversaciones (dos hilos) esperen aprobación sin mezclarse.
- **Rechazar también es una observación:** si la persona dice que no, el modelo debe enterarse. Por eso cada llamada recibe un `ToolMessage` que dice que no se ejecutó, igual que un error de herramienta en el laboratorio 1.

## Puede usar OpenCode, con la misma condición

Úselo en modo **Plan** para preguntar ("¿qué hace `Command(goto=...)`?", "¿por qué la prueba del hilo A y el hilo B?"), y escriba usted el código.

## Para ir más allá (opcional)

1. Agregue la opción de **editar**: que la persona pueda cambiar los argumentos antes de aprobar (por ejemplo, el nombre del reporte). Pista: `interrupt()` puede devolver un diccionario, no solo `True` o `False`.
2. Conecte su agente al servidor MCP de la demo: `herramientas_mcp()` de `demo/comun.py` entrega herramientas que ya traen `readOnlyHint` en su `metadata`.
