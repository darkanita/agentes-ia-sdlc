# Sesión 4 — El harness II: herramientas, MCP, permisos y aprobación humana

**2 horas.** Requisito: haber hecho `git pull` y `python -m pip install -r requirements.txt` (hay librerías nuevas: `mcp` y `langchain-mcp-adapters`).

## Objetivo

En la sesión 3 le dimos al agente **instrucciones**. Hoy decidimos **qué puede hacer**: con qué herramientas, quién puede usar cada una y cuándo debe detenerse a pedir permiso.

| Pieza del harness | Pregunta que responde | Hoy |
|---|---|---|
| **Herramientas** | ¿Qué puede hacer el agente? | Herramientas bien diseñadas: nombre, descripción, entradas, errores, lectura o escritura |
| **MCP** | ¿Cómo se las damos a cualquier agente? | Un servidor MCP de indicadores que usan **OpenCode** (dirección 1) y **nuestro agente** (dirección 2) |
| **Permisos por rol** | ¿Quién puede usar cada herramienta? | El servidor solo entrega las herramientas del rol. Lo demás no existe para el agente |
| **Aprobación humana** | ¿Cuándo debe detenerse? | `interrupt()` de LangGraph: antes de escribir, el agente pausa y espera a una persona |

> **Idea central:** una regla en las instrucciones ("no consultes estudiantes") es una **petición**: el modelo puede no cumplirla. Un permiso (la herramienta no existe para ese rol) o una aprobación (el grafo se detiene) es un **control**: no depende de que el modelo obedezca.

## Agenda

| Tiempo | Bloque | Material |
|---|---|---|
| 0:00 – 0:10 | Entorno al día y repaso de la sesión 3 | `git pull`, `pip install` |
| 0:10 – 1:05 | **Práctica guiada: LangGraph con OpenCode como tutor**: grafo sin IA, herramientas por dentro, el agente y un grafo que pausa | [`LANGGRAPH_CON_OPENCODE.md`](LANGGRAPH_CON_OPENCODE.md), `demo/herramientas_a_fondo.py`, `demo/00_pausa_sin_llm.py` |
| 1:05 – 1:25 | Demo: MCP, permisos por rol y aprobación humana en el agente | `demo/01_cliente_mcp.py`, `demo/02_agente_mcp.py`, `demo/03_aprobacion_humana.py` |
| 1:25 – 1:45 | Demo: una arquitectura multiagente (supervisor, analista y redactor) | `demo/05_multiagente.py` |
| 1:45 – 2:00 | Hito 2 y trabajo autónomo | `plantillas/HARNESS.md`, `autonomo/` |

El laboratorio 3 y conectar el servidor MCP a OpenCode quedan como trabajo autónomo.

> **Primero:** [`LANGGRAPH_CON_OPENCODE.md`](LANGGRAPH_CON_OPENCODE.md) (práctica guiada). **Después:** [`PASO_A_PASO.md`](PASO_A_PASO.md) (MCP, roles y aprobación).

## Cómo leer el código de hoy

Lea los archivos en este orden. Cada uno agrega **una sola idea** al anterior:

| Archivo | Qué agrega | Líneas clave |
|---|---|---|
| `demo/herramientas_a_fondo.py` | Una herramienta por dentro, sin modelo: definir (`@tool`), describir (lo que ve el modelo), pedir (`tool_calls`) y ejecutar (`ToolNode`), con errores | `convert_to_openai_tool`, `ToolMessage` |
| `demo/00_pausa_sin_llm.py` | Un grafo sin IA que se detiene a preguntarle a una persona: `interrupt()`, checkpointer y `Command(resume=...)` | `confirmar`, `InMemorySaver` |
| `demo/servidor_mcp.py` | Las herramientas de la sesión 3, ahora en un **servidor MCP**. Solo registra las del rol | `POLITICA`, `registrar`, `@registrar(LECTURA)` |
| `demo/01_cliente_mcp.py` | Hablarle al servidor sin IA: `initialize`, `tools/list`, `tools/call` | `list_tools`, `call_tool` |
| `demo/comun.py` | Conectar el servidor a LangGraph: sus herramientas llegan como herramientas de LangChain | `herramientas_mcp`, `solo_lectura` |
| `demo/02_agente_mcp.py` | El grafo de la sesión 3, sin cambios, con herramientas MCP | `async with herramientas_mcp(...)` |
| `demo/03_aprobacion_humana.py` | Un nodo `aprobar` que pausa con `interrupt()` y un checkpointer para retomar | `interrupt`, `Command`, `InMemorySaver` |
| `demo/04_create_agent_hitl.py` | El atajo: `create_agent` con `HumanInTheLoopMiddleware` | `interrupt_on` |
| `demo/05_multiagente.py` | Un equipo: cada agente es un nodo y un supervisor decide quién sigue | `supervisor`, `como_nodo`, `Decision` |

### El vocabulario de hoy

| Término | Qué es | En la demo |
|---|---|---|
| **MCP** (*Model Context Protocol*) | Un estándar abierto para ofrecer herramientas (y datos) a cualquier agente | El servidor `indicadores` |
| **Servidor MCP** | Un programa que expone herramientas. No sabe qué modelo lo usa | `servidor_mcp.py` |
| **Cliente MCP** | Quien se conecta al servidor y usa sus herramientas: OpenCode, nuestro agente | `01_cliente_mcp.py`, `herramientas_mcp()` |
| **stdio** | El cliente arranca el servidor como un proceso y le habla por la entrada y salida estándar. Por eso el servidor **nunca** debe usar `print()` | `"transport": "stdio"` |
| **`tools/list` y `tools/call`** | Las dos preguntas del protocolo: "¿qué herramientas tienes?" y "ejecuta esta" | |
| **Anotaciones** | Pistas que el servidor da sobre cada herramienta, como `readOnlyHint` (solo lectura) | `LECTURA`, `ESCRITURA` |
| **RBAC** | Control de acceso basado en roles: cada rol ve solo sus herramientas. **Negar por defecto** | `POLITICA` |
| **`interrupt()`** | Pausa el grafo y entrega un valor a quien lo ejecuta | `nodo_aprobar` |
| **Checkpointer** | Guarda el estado del grafo en cada paso para poder pausar y retomar, por hilo (`thread_id`) | `InMemorySaver()` |
| **`Command`** | Lo que devuelve un nodo para decir a dónde sigue y qué cambia en el estado; también reanuda una pausa | `Command(goto=...)`, `Command(resume=...)` |

### Un servidor, dos direcciones

```mermaid
graph LR
    O[OpenCode<br/>dirección 1] -- stdio --> S[servidor MCP<br/>indicadores]
    A[nuestro agente LangGraph<br/>dirección 2] -- stdio --> S
    S --> P[proyecto indicadores<br/>datos sintéticos]
```

### El agente con aprobación humana

```mermaid
graph TD
    START([inicio]) --> modelo
    modelo -. no pide herramientas .-> END([fin])
    modelo -. solo lectura .-> herramientas
    modelo -. escritura .-> aprobar
    aprobar -. sí .-> herramientas
    aprobar -. no .-> modelo
    herramientas --> modelo
```

### Un equipo de agentes (multiagente)

```mermaid
graph TD
    START([inicio]) --> supervisor
    supervisor -. analista .-> analista[analista<br/>con herramientas]
    supervisor -. redactor .-> redactor[redactor<br/>sin herramientas]
    supervisor -. FIN .-> END([fin])
    analista --> supervisor
    redactor --> supervisor
```

Es la arquitectura **supervisor**: un agente por responsabilidad, cada uno con sus instrucciones y sus herramientas, y un nodo que decide quién trabaja. En la sesión 6 la construimos para su caso.

**Para profundizar:** [`complementos/sucursal_bancaria_multiagente.ipynb`](complementos/README.md) compara tres arquitecturas (router, supervisor y jerárquica con subgrafos) sobre el mismo caso, con una interfaz que muestra quién le habla a quién.

### Roles de la demo

| Herramienta | Tipo | `analista` | `coordinador` |
|---|---|---|---|
| `listar_opciones` | lectura | ✅ | ✅ |
| `tasa_aprobacion` | lectura | ✅ | ✅ |
| `tasa_desercion` | lectura | ✅ | ✅ |
| `promedio_estudiante` | lectura (dato personal) | ❌ | ✅ |
| `guardar_reporte` | **escritura** (pide aprobación) | ✅ | ✅ |

Cualquier otro rol no ve ninguna herramienta.

## Ejecutar

```bash
python sesion-04/demo/01_cliente_mcp.py                       # rol analista
python sesion-04/demo/01_cliente_mcp.py --rol coordinador
python sesion-04/demo/02_agente_mcp.py --simulado
python sesion-04/demo/02_agente_mcp.py --simulado "¿Cuál es el promedio del estudiante E10001?"
python sesion-04/demo/02_agente_mcp.py --simulado --rol coordinador "¿Cuál es el promedio del estudiante E10001?"
python sesion-04/demo/03_aprobacion_humana.py --simulado      # le pregunta si aprueba
python sesion-04/demo/04_create_agent_hitl.py --simulado
python sesion-04/demo/herramientas_a_fondo.py
python sesion-04/demo/05_multiagente.py --simulado
python -m pytest sesion-04/laboratorio/tests -q                # laboratorio 3: al inicio fallan las 12
```

Con llave de Groq u OpenRouter en `.env`, quite `--simulado` para usar un modelo real. Para usar su proyecto corregido: `--proyecto ../practica-indicadores`. Los reportes que apruebe quedan en la carpeta `reportes/` de ese proyecto.

## Seguridad: lo que MCP no resuelve solo

- **Los servidores MCP son código que usted ejecuta.** Instale solo servidores de fuentes confiables y lea qué herramientas exponen.
- **Las anotaciones son pistas, no garantías.** Un servidor podría declarar "solo lectura" y no serlo. Por eso el permiso se aplica en el servidor y la aprobación en el cliente.
- **El servidor valida sus entradas** (`guardar_reporte` rechaza nombres raros): el modelo puede mandar cualquier cosa.
- **Con transporte HTTP** (un servidor remoto), la identidad no viene de una variable de entorno: MCP usa OAuth 2.1 y cada herramienta puede exigir permisos (*scopes*) del token.
