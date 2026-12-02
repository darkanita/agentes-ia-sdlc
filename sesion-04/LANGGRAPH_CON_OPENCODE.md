# Práctica guiada · Aprender LangGraph con OpenCode como tutor

**55 minutos.** Cinco pasos: un grafo sin IA, cambiarlo, las herramientas por dentro, el agente y un grafo que se detiene a preguntarle a una persona. Después, la docente muestra cómo se arma un **equipo de agentes** (multiagente). En cada paso: **predecir → ejecutar → preguntarle a OpenCode → cambiar algo**.

## Cómo usar OpenCode como tutor

| Para | Agente | Regla |
|---|---|---|
| Entender código | **Plan** (`Tab` para cambiar) | Solo lee y explica: no cambia archivos |
| Cambiar código | **Build** | Solo en su carpeta `mis-pruebas/`. Lea el cambio antes de aprobarlo |

- **Prediga antes de ejecutar.** Escriba en una línea qué cree que va a pasar. Equivocarse ahí es donde se aprende.
- **No copie respuestas sin entenderlas.** Si la explicación usa una palabra que no conoce, pregúntela.
- Los archivos del curso **no se modifican** (el `git pull` de la próxima clase fallaría). Para cambiar algo, cópielo primero a `mis-pruebas/`, que git ignora.

## 0. Preparar (3 min)

En la carpeta del curso, con el entorno activado:

```bash
git pull
python -m pip install -r requirements.txt
```

```powershell
# PowerShell
mkdir mis-pruebas
Copy-Item sesion-03\demo\01_grafo_sin_llm.py mis-pruebas\mi_grafo.py
Copy-Item sesion-04\demo\00_pausa_sin_llm.py mis-pruebas\mi_pausa.py
Copy-Item sesion-04\demo\herramientas_a_fondo.py mis-pruebas\mis_herramientas.py
```

```bash
# macOS / Linux
mkdir -p mis-pruebas
cp sesion-03/demo/01_grafo_sin_llm.py mis-pruebas/mi_grafo.py
cp sesion-04/demo/00_pausa_sin_llm.py mis-pruebas/mi_pausa.py
cp sesion-04/demo/herramientas_a_fondo.py mis-pruebas/mis_herramientas.py
```

Abra OpenCode **en la carpeta del curso** (`opencode`) y póngalo en el agente **Plan**.

## Paso 1 · Un grafo sin IA: estado, nodos y aristas (10 min)

**Prediga:** el programa evalúa las notas 4.2, 3.0, 2.9 y 7.0. ¿Qué imprime cada una?

```bash
python mis-pruebas/mi_grafo.py
python mis-pruebas/mi_grafo.py --dibujar      # pegue el resultado en https://mermaid.live
```

**Pregúntele a OpenCode (Plan):**

```
Explícame mis-pruebas/mi_grafo.py como si nunca hubiera usado LangGraph. Usa la nota 2.9 como ejemplo y sigue su recorrido: qué tiene el estado al entrar a cada nodo, qué devuelve cada nodo y por qué el siguiente nodo es ese. Al final, dime en una frase qué hace compile() y qué hace invoke().
```

```
¿Por qué los nodos devuelven solo lo que cambian y no el estado completo?
```

**Compruebe que entendió** (responda usted, después confírmelo con OpenCode): si `validar` devolviera `{"resultado": "valida"}` siempre, ¿qué imprimiría con la nota 7.0?

## Paso 2 · Cambiar el grafo: un nodo y una decisión nuevos (10 min)

Cambie a **Build** y pida:

```
En mis-pruebas/mi_grafo.py agrega un nodo "excelente" para las notas de 4.5 o más, con el mensaje "<nota> → aprueba con excelencia". La función decidir debe enviar ahí esas notas. Agrega 4.8 a la lista de notas que se evalúan. No cambies nada más y explícame cada cambio.
```

Antes de aprobar el cambio, ubique en lo que propone: (1) la función nueva, (2) `add_node`, (3) el cambio en `decidir` y en la lista de `add_conditional_edges`, (4) la arista del nodo nuevo hacia `END`.

```bash
python mis-pruebas/mi_grafo.py
python mis-pruebas/mi_grafo.py --dibujar
```

**Para pensar** (en Plan): `¿Qué error aparece si agrego el nodo pero olvido la arista de "excelente" hacia END? Explícamelo sin cambiar el archivo.` Si quiere, compruébelo usted: borre esa línea, ejecute y vuelva a ponerla.

## Paso 3 · Las herramientas por dentro (15 min)

Un agente usa una herramienta en cuatro momentos: **definir** (`@tool`), **describir** (lo que ve el modelo), **pedir** (el modelo responde `tool_calls`, no ejecuta nada) y **ejecutar** (`ToolNode` devuelve un `ToolMessage`).

**Prediga:** ¿el modelo ve el código de la función? ¿Qué pasa si pide una herramienta que no existe?

```bash
python mis-pruebas/mis_herramientas.py
```

**Pregúntele a OpenCode (Plan):**

```
En mis-pruebas/mis_herramientas.py, explícame los cuatro momentos (definir, describir, pedir, ejecutar). ¿De dónde saca @tool el nombre, la descripción y los parámetros? ¿Para qué sirve el tool_call_id? ¿Por qué con handle_tool_errors=True los errores no detienen el programa?
```

**Cambie** (Build):

```
En mis-pruebas/mis_herramientas.py, dentro de crear_herramientas, agrega una herramienta promedio_asignatura(asignatura: str, periodo: str) -> float que calcule el promedio de nota_final de esa asignatura en ese periodo (dos decimales) y que lance ValueError con un mensaje claro si no hay datos. Agrégala a la lista que se devuelve y agrega en el paso 3 un tool_call de ejemplo para Cálculo I en 2026-1. Explícame cada cambio.
```

Ejecute de nuevo y busque su herramienta en la salida: ¿cómo quedó la descripción que verá el modelo? ¿Qué devolvió?

**Para pensar** (Plan): `Si borro el docstring de promedio_asignatura, ¿qué vería el modelo y por qué eso es un problema?`

> Con llave en `.env`, el paso 3 lo puede hacer un modelo real: `python sesion-04/demo/herramientas_a_fondo.py --con-modelo` (desde el archivo del curso).

## Paso 4 · El agente es el mismo tipo de grafo (10 min)

```bash
python sesion-03/demo/02_agente_langgraph.py --simulado
python sesion-03/demo/02_agente_langgraph.py --dibujar
```

**Prediga:** en el dibujo hay dos nodos y una flecha que vuelve hacia atrás. ¿Por qué un agente necesita volver?

**Pregúntele a OpenCode (Plan):**

```
Compara mis-pruebas/mi_grafo.py con la función construir de sesion-03/demo/02_agente_langgraph.py. Haz una tabla con: el estado, los nodos, las aristas, la arista condicional y quién decide el siguiente paso en cada grafo. Después explica qué es MessagesState y por qué los mensajes se van acumulando.
```

```
En la salida de 02_agente_langgraph.py --simulado aparecen líneas ACTUAR, OBSERVAR y RESPUESTA. ¿Qué nodo produce cada una y en qué orden se ejecutan los nodos?
```

**Compruebe que entendió:** ¿qué pasaría si `decidir` devolviera siempre `"herramientas"`? ¿Qué lo detiene? (Pista: `MAX_PASOS`.)

## Paso 5 · Pausar el grafo para que decida una persona (10 min)

Es lo que usa la demo de hoy para que el agente pida permiso antes de guardar un reporte, pero sin IA.

**Prediga:** con la nota 3.5, ¿cuántas veces se imprime `[confirmar] entrando al nodo`?

```bash
python mis-pruebas/mi_pausa.py           # responda s
python mis-pruebas/mi_pausa.py 2.0       # responda n
python mis-pruebas/mi_pausa.py 7
```

**Pregúntele a OpenCode (Plan):**

```
En mis-pruebas/mi_pausa.py explícame interrupt(), el checkpointer (InMemorySaver), el thread_id y Command(resume=...). ¿Por qué "[confirmar] entrando al nodo" se imprime dos veces? ¿Qué pasaría si en confirmar guardara la nota en REGISTRO antes de llamar a interrupt()?
```

**Cambie** (Build):

```
En mis-pruebas/mi_pausa.py, haz que solo se pida confirmación cuando la nota sea menor que 3.0; las notas de 3.0 o más se registran directamente. Cambia el grafo, no el nodo confirmar. Explícame qué arista cambiaste.
```

```bash
python mis-pruebas/mi_pausa.py 4.0       # ¿pregunta?
python mis-pruebas/mi_pausa.py 2.5       # ¿pregunta?
python mis-pruebas/mi_pausa.py --dibujar
```

## Lo que se lleva

| Pieza | En una frase |
|---|---|
| Estado | El diccionario que viaja por el grafo |
| Nodo | Una función que recibe el estado y devuelve lo que cambia |
| Arista | "Después de este nodo, sigue este otro" |
| Arista condicional | Una función que mira el estado y elige el siguiente nodo |
| Herramienta | Nombre + descripción + esquema de parámetros. El modelo solo **pide** (`tool_calls`); `ToolNode` **ejecuta** y devuelve un `ToolMessage` |
| Agente | Un grafo con un ciclo: modelo → herramientas → modelo, hasta que el modelo responde |
| `interrupt()` | Detiene el grafo para que una persona decida |
| Checkpointer + `thread_id` | Guardan dónde quedó, para retomar con `Command(resume=...)` |
| Multiagente | Otro grafo donde cada nodo es un agente completo y un supervisor decide quién sigue |


## Después: un equipo de agentes (demo de la docente)

```bash
python sesion-04/demo/05_multiagente.py --simulado
python sesion-04/demo/05_multiagente.py --dibujar
```

Un **supervisor** decide quién trabaja: el **analista** (consulta cifras con herramientas) o el **redactor** (escribe el informe, sin herramientas). Cada uno es un agente como el del paso 4, y en el equipo cada agente es un **nodo**. Pregúntele a OpenCode (Plan): `En sesion-04/demo/05_multiagente.py, ¿qué ve cada agente, qué llega al estado compartido y quién decide el siguiente nodo? Compáralo con el agente del paso 4.`

Con esto, siga también la demo de la docente: el agente de la sesión 3 con herramientas MCP, permisos por rol y un nodo que pide aprobación ([`PASO_A_PASO.md`](PASO_A_PASO.md), secciones 1, 2 y 4).
