# Laboratorio 2 · Su agente como grafo de LangGraph

En la sesión 2 escribió el ciclo de un agente a mano. Hoy lo arma con LangGraph y le agrega dos piezas del harness: **instrucciones** que van siempre primero y un **límite de pasos** que vive en el estado.

No necesita red ni llave: las pruebas usan un LLM falso.

## El grafo que va a construir

```mermaid
graph TD
    START([inicio]) --> modelo
    modelo -. no pide herramientas .-> END([fin])
    modelo -. pide herramientas y quedan pasos .-> herramientas
    modelo -. pide herramientas y NO quedan pasos .-> limite
    herramientas --> modelo
    limite --> END
```

## Qué hay que hacer

Abra `agente_grafo.py` y complete:

| TODO | Qué | Pista |
|---|---|---|
| 1 | El estado: agregue un campo `pasos: int` | `MessagesState` ya trae `messages` |
| 2 | El nodo `modelo`: instrucciones primero, luego la conversación; suma 1 a `pasos` | Compare con `nodo_modelo` de `demo/02_agente_langgraph.py` |
| 3 | La arista condicional `decidir`: `END`, `"limite"` o `"herramientas"` | El orden de las preguntas importa |
| 4 | Armar el grafo: tres nodos, la arista condicional y las aristas fijas; compilarlo | `ToolNode(herramientas, handle_tool_errors=True)` |

```bash
python -m pytest sesion-03/laboratorio/tests -q
```

Empiece con 9 pruebas en rojo y termine con 9 en verde. Lea las pruebas: son la especificación.

## Puede usar OpenCode, con la misma condición

Úselo en modo **Plan** para preguntar ("¿qué espera esta prueba?", "¿qué es un reducer en LangGraph?"), y escriba usted el código.

## Para ir más allá (opcional)

1. Conecte su agente a las herramientas reales: `from comun import herramientas, modelo` (en `demo/`) y pruébelo con su llave.
2. Imprima el grafo con `agente.get_graph().draw_mermaid()` y compárelo con el dibujo de arriba.
