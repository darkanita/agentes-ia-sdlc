# Sesión 3 — El harness I: instrucciones y contexto, en las dos direcciones

**2 horas.** Requisito: haber hecho `git pull` y `python -m pip install -r requirements.txt` (hay librerías nuevas).

## Objetivo

Entender que lo que un agente **sabe** y **debe hacer** se lo damos nosotros, por escrito, y aprender a construir agentes con **LangGraph**:

| Dirección | El agente | Sus instrucciones | Hoy |
|---|---|---|---|
| **1. Agentes en el SDLC** | OpenCode | `AGENTS.md` del repositorio | Escribir un buen `AGENTS.md` y ver cómo cambia lo que hace el agente |
| **2. El SDLC de un agente** | Su producto (Python + LangGraph) | El mensaje de sistema (*system prompt*) | El agente de la sesión 2 como grafo de LangGraph, y unas instrucciones que lo vuelven confiable |

## Agenda

| Tiempo | Bloque | Material |
|---|---|---|
| 0:00 – 0:10 | Entorno al día y repaso de la sesión 2 | `git pull`, `pip install` |
| 0:10 – 0:20 | El harness I: instrucciones y contexto | Presentación |
| 0:20 – 0:30 | LangGraph sin IA: estado, nodos y aristas | `demo/01_grafo_sin_llm.py` |
| 0:30 – 0:55 | El agente de la sesión 2 como grafo, parte por parte | `demo/02_agente_langgraph.py`, `demo/03_create_agent.py` |
| 0:55 – 1:15 | Instrucciones del agente producto: de "eres útil" a un harness | `demo/instrucciones/` |
| 1:15 – 1:40 | `AGENTS.md`: las instrucciones del agente de código | `plantillas/AGENTS.md` y `plantillas/AGENTS.ejemplo.md` |
| 1:40 – 1:55 | Laboratorio 2: su agente como grafo | `laboratorio/` |
| 1:55 – 2:00 | Trabajo autónomo | `autonomo/` |

> **Paso a paso de la clase, con los comandos y prompts:** [`PASO_A_PASO.md`](PASO_A_PASO.md)

## Cómo leer el código de hoy

Lea los archivos en este orden. Cada uno agrega **una sola idea** al anterior:

| Archivo | Qué agrega | Líneas clave |
|---|---|---|
| `../sesion-02/demo/agente_minimo.py` | El ciclo del agente escrito a mano con un `for` | `for paso in range(...)` |
| `demo/01_grafo_sin_llm.py` | Las piezas de LangGraph sin IA: estado, nodos, aristas, arista condicional | `StateGraph`, `add_node`, `add_edge`, `add_conditional_edges` |
| `demo/comun.py` | El modelo y las herramientas. `@tool` convierte una función en herramienta leyendo su docstring | `@tool`, `ChatOpenAI(base_url=...)` |
| `demo/02_agente_langgraph.py` | El mismo ciclo de la sesión 2, como grafo: nodo `modelo` ⇄ nodo `herramientas` | `nodo_modelo`, `ToolNode`, `decidir` |
| `demo/03_create_agent.py` | El atajo: el mismo grafo en una línea | `create_agent(...)` |

### El vocabulario de LangGraph

| Término | Qué es | En el agente |
|---|---|---|
| **Estado** | Lo que viaja por el grafo. Cada nodo lo lee y devuelve solo lo que cambia | `MessagesState`: la lista de mensajes de la conversación |
| **Nodo** | Una función de Python | `modelo` (razonar) y `herramientas` (actuar y observar) |
| **Arista** | "Después de este nodo sigue este otro" | `herramientas → modelo`: después de observar, vuelve a razonar |
| **Arista condicional** | Una función que mira el estado y elige el siguiente nodo | `decidir`: ¿pidió herramientas? → `herramientas`; si no → `END` |
| **START / END** | Dónde empieza y dónde termina | |
| **compile()** | Convierte el grafo en algo que se puede ejecutar | `agente = grafo.compile()` |
| **invoke / stream** | Ejecutar todo de una vez, o paso a paso viendo cada nodo | `agente.stream(..., stream_mode="updates")` |

### El agente como grafo

```mermaid
graph TD
    START([inicio]) --> modelo
    modelo -. pidió herramientas .-> herramientas
    modelo -. no pidió nada .-> END([fin])
    herramientas --> modelo
```

### Tres formas del mismo agente

| | `agente_minimo.py` (sesión 2) | `02_agente_langgraph.py` | `03_create_agent.py` |
|---|---|---|---|
| Cómo se escribe | Un `for` a mano | Un grafo armado a mano | Una función que arma el grafo |
| Líneas del ciclo | ~25 | ~20 | 1 |
| Cuándo usarlo | Para entender qué pasa por dentro | Cuando necesita pasos propios: aprobación humana, varios agentes, validaciones | Cuando el ciclo estándar basta |

## Ejecutar

```bash
python sesion-03/demo/01_grafo_sin_llm.py
python sesion-03/demo/02_agente_langgraph.py --simulado          # sin red ni llave
python sesion-03/demo/02_agente_langgraph.py --dibujar           # el grafo en Mermaid (péguelo en mermaid.live)
python sesion-03/demo/03_create_agent.py --simulado
python -m pytest sesion-03/laboratorio/tests -q                   # laboratorio 2: al inicio fallan las 9
```

Con llave de Groq u OpenRouter en `.env`, quite `--simulado` para usar un modelo real. Para usar su proyecto corregido en la sesión 2: `--proyecto ../practica-indicadores`.
