# Sesión 4 · Paso a paso

> **Hoy se empieza por la práctica guiada** [`LANGGRAPH_CON_OPENCODE.md`](LANGGRAPH_CON_OPENCODE.md). Este documento es para la segunda parte (la demo de MCP, roles y aprobación) y para el trabajo autónomo: la sección 3 (OpenCode con MCP) y la 5 (laboratorio 3) se hacen en casa.

## 0. Entorno al día

En la carpeta del curso, con el entorno activado (`(.venv)` al inicio de la terminal):

```bash
git pull
python -m pip install -r requirements.txt       # hoy se instalan mcp y langchain-mcp-adapters
python -c "import mcp, langchain_mcp_adapters; print('MCP listo')"
```

## 1. Hablarle a un servidor MCP, sin IA

```bash
python sesion-04/demo/01_cliente_mcp.py
python sesion-04/demo/01_cliente_mcp.py --rol coordinador
python sesion-04/demo/01_cliente_mcp.py --rol invitado
```

Abra `sesion-04/demo/servidor_mcp.py` y ubique:

1. `POLITICA`: qué herramientas ve cada rol.
2. `registrar`: solo registra una herramienta si el rol la tiene permitida.
3. Las herramientas: son las funciones de la sesión 3. El **docstring** sigue siendo la descripción que ve el modelo.
4. `guardar_reporte`: la única de **escritura**. Mire cómo valida el nombre antes de escribir.

**Preguntas:** ¿cuántas herramientas recibe cada rol? ¿Qué responde el servidor cuando se le pide una herramienta que el rol no tiene? ¿Qué pasa con el error de 2024-1: tumba el programa o vuelve como resultado?

## 2. Nuestro agente, con las herramientas del servidor

```bash
python sesion-04/demo/02_agente_mcp.py --simulado
python sesion-04/demo/02_agente_mcp.py --simulado "¿Cuál es el promedio del estudiante E10001?"
python sesion-04/demo/02_agente_mcp.py --simulado --rol coordinador "¿Cuál es el promedio del estudiante E10001?"
```

Abra `sesion-04/demo/02_agente_mcp.py`: `construir` es **el mismo grafo de la sesión 3**. Lo único nuevo es `herramientas_mcp(...)` (en `comun.py`): arranca el servidor y trae sus herramientas.

Con llave en `.env`, sin `--simulado` y con su proyecto corregido:

```bash
python sesion-04/demo/02_agente_mcp.py --proyecto ../practica-indicadores "¿Cuál es el promedio del estudiante E10001?"
python sesion-04/demo/02_agente_mcp.py --proyecto ../practica-indicadores --rol coordinador "¿Cuál es el promedio del estudiante E10001?"
```

**Compare con la sesión 3:** allá la regla "no respondas sobre estudiantes individuales" estaba en las instrucciones (el modelo podía ignorarla). Aquí, con el rol `analista`, la herramienta **no existe**.

## 3. El mismo servidor en OpenCode

El servidor no sabe quién lo usa: también sirve para el agente de código. Copie la configuración de la sesión en su `practica-indicadores` (reemplaza la de la sesión 2; trae los mismos permisos y agrega el servidor MCP):

```powershell
# PowerShell, desde la carpeta del curso
Copy-Item sesion-04\demo\opencode.json ..\practica-indicadores\opencode.json
```

```bash
# macOS / Linux, desde la carpeta del curso
cp sesion-04/demo/opencode.json ../practica-indicadores/opencode.json
```

> La configuración supone que `practica-indicadores` y la carpeta del curso (`agentes-ia-sdlc`) están **una al lado de la otra**. Si no, corrija la ruta del servidor en `command`.

Abra `opencode.json` y ubique:

- `mcp.servers.indicadores`: cómo arrancar el servidor (`command`) y con qué rol (`environment`).
- `"codemode": false`: las herramientas aparecen directamente, como `indicadores_tasa_aprobacion`.
- Las dos últimas reglas de `permissions`: las herramientas del servidor se permiten, **salvo** `guardar_reporte`, que pide permiso. Gana la última regla que coincida.

Luego, en `practica-indicadores`, con el entorno del curso activado:

```bash
opencode mcp list        # ¿aparece "indicadores" conectado?
opencode
```

En OpenCode, `/mcps` muestra los servidores. En el agente **Build**, pida:

```
Usa las herramientas de indicadores para comparar la tasa de aprobación de Cálculo I por programa en 2026-1. Luego guarda un reporte llamado aprobacion-calculo-2026-1 con una tabla.
```

¿Le pidió permiso antes de `guardar_reporte`? ¿Y antes de las consultas? Pruebe también:

```
¿Cuál es el promedio del estudiante E10001?
```

Cambie `"ROL": "analista"` por `"ROL": "coordinador"` en `opencode.json`, reinicie OpenCode y repita la pregunta.

## 4. Aprobación humana con interrupt()

```bash
python sesion-04/demo/03_aprobacion_humana.py --simulado
```

El agente consulta la tasa y quiere guardar un reporte: el grafo se **pausa** y le pregunta. Responda `n` la primera vez y `s` la segunda. Después de aprobar, abra la carpeta `proyectos/indicadores/reportes/`.

Abra `sesion-04/demo/03_aprobacion_humana.py` y ubique:

1. `sensibles`: las herramientas que **no** son de solo lectura (lo dice el servidor con `readOnlyHint`).
2. `decidir`: ahora tiene tres salidas.
3. `nodo_aprobar`: `interrupt(...)` pausa; `Command(goto=...)` dice a dónde seguir. Si rechaza, el modelo recibe una observación que lo dice.
4. `compile(checkpointer=InMemorySaver())` y el `thread_id`: sin ellos no se puede retomar.
5. En `main`, el ciclo: ejecutar → ¿hay pausa? → preguntar → `Command(resume=...)`.

El atajo, con el mismo resultado:

```bash
python sesion-04/demo/04_create_agent_hitl.py --simulado
```

## 5. Laboratorio 3

```bash
python -m pytest sesion-04/laboratorio/tests -q      # 12 en rojo: es lo esperado
```

Enunciado: [`laboratorio/ENUNCIADO.md`](laboratorio/ENUNCIADO.md)

## 6. Hito 2: el harness de su agente

Con [`plantillas/HARNESS.md`](plantillas/HARNESS.md), la pareja diseña el harness de su caso: herramientas, roles, qué requiere aprobación, límites y cinco casos para saber si funciona. Empiecen en clase por la tabla de herramientas.

Trabajo para la sesión 5: [`autonomo/INSTRUCCIONES.md`](autonomo/INSTRUCCIONES.md)
