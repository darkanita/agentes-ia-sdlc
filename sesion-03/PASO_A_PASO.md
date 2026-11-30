# Sesión 3 · Paso a paso

## 0. Entorno al día

En la carpeta del curso, con el entorno activado (`(.venv)` al inicio de la terminal):

```bash
git pull
python -m pip install -r requirements.txt       # hoy se instala LangGraph
python -c "import langgraph; print('LangGraph listo')"
```

## 1. LangGraph sin IA

```bash
python sesion-03/demo/01_grafo_sin_llm.py
python sesion-03/demo/01_grafo_sin_llm.py --dibujar
```

Abra `sesion-03/demo/01_grafo_sin_llm.py` y ubique: el **estado** (`class Estado`), los **nodos** (las funciones), la **arista condicional** (`decidir`) y cómo se **arma** el grafo (`add_node`, `add_edge`). Copie la salida de `--dibujar` en [mermaid.live](https://mermaid.live) para ver el dibujo.

**Pruebe:** cambie `>= 3.0` por `> 3.0` en `decidir` y vuelva a ejecutar. ¿Qué pasa con la nota 3.0? (Es el error de la sesión 2.) Devuélvalo a `>=`.

## 2. El agente de la sesión 2, como grafo

```bash
python sesion-03/demo/02_agente_langgraph.py --simulado
python sesion-03/demo/02_agente_langgraph.py --dibujar
```

Abra `sesion-03/demo/02_agente_langgraph.py` y ubique las cuatro partes de `construir`:

1. `bind_tools`: el modelo conoce las herramientas.
2. `nodo_modelo`: razonar (instrucciones + conversación).
3. `ToolNode`: actuar y observar.
4. `decidir` y las aristas: el ciclo.

Si tiene llave en `.env`, sin `--simulado` y con su proyecto corregido:

```bash
python sesion-03/demo/02_agente_langgraph.py --proyecto ../practica-indicadores "Compara la deserción de la cohorte 2021-1 entre los tres programas en 2026-1"
```

El atajo con el mismo grafo por dentro:

```bash
python sesion-03/demo/03_create_agent.py --simulado
python sesion-03/demo/03_create_agent.py --dibujar
```

## 3. Las instrucciones del agente producto

Compare `sesion-03/demo/instrucciones/v1_minimas.md` con `v2_harness.md`. Con llave en `.env`, haga las mismas preguntas con las dos:

```bash
python sesion-03/demo/02_agente_langgraph.py --instrucciones sesion-03/demo/instrucciones/v1_minimas.md "¿Cuál fue la tasa de aprobación de Cálculo I en 2024-1?"
python sesion-03/demo/02_agente_langgraph.py --instrucciones sesion-03/demo/instrucciones/v2_harness.md "¿Cuál fue la tasa de aprobación de Cálculo I en 2024-1?"
```

Otras preguntas para comparar:
- `¿Cómo le fue a Cálculo I?`
- `¿Cuál es el promedio del estudiante E10001?`
- `¿Qué programa tiene más deserción?`

¿En qué se diferencian las respuestas? ¿Cuál inventó, cuál preguntó, cuál se negó?

## 4. AGENTS.md: las instrucciones de OpenCode

En su `practica-indicadores` ya existe un `AGENTS.md` (lo generó `/init` en la sesión 2). Mejórelo con la plantilla [`plantillas/AGENTS.md`](plantillas/AGENTS.md): estructura, comandos, reglas del negocio, datos, convenciones, cómo se trabaja, qué no debe tocar, cuándo preguntar y qué significa terminado.

Si se atasca, mire el ejemplo completo para este mismo proyecto: [`plantillas/AGENTS.ejemplo.md`](plantillas/AGENTS.ejemplo.md). Úselo para comparar, no para copiar: el objetivo es aprender qué información necesita el agente.

Luego abra `opencode` (con el entorno activado) y, en el agente **Build**, pida:

```
Agrega a calculos.py una función tasa_reprobacion(calificaciones, asignatura, periodo) que sea el complemento de tasa_aprobacion.
```

¿Siguió las reglas de su `AGENTS.md`? (¿Escribió primero la prueba? ¿Respetó el estilo? ¿Tocó solo lo necesario?) Revise el `git diff` antes de aceptar.

## 5. Laboratorio 2

```bash
python -m pytest sesion-03/laboratorio/tests -q      # 9 en rojo: es lo esperado
```

Enunciado: [`laboratorio/ENUNCIADO.md`](laboratorio/ENUNCIADO.md) · Trabajo para la sesión 4: [`autonomo/INSTRUCCIONES.md`](autonomo/INSTRUCCIONES.md)
