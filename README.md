# Fundamentos de agentes de IA y sistemas multiagente — Laboratorios

Material práctico del curso: **20 horas, 10 sesiones de 2 horas**.

El curso trabaja en dos direcciones del ciclo de vida del software, sobre el mismo caso:

1. **Agentes en el SDLC:** usar agentes de código para requisitos, diseño, codificación, pruebas, revisión, despliegue y operación.
2. **El SDLC de un agente:** diseñar, construir, evaluar, desplegar y operar productos que son agentes o sistemas multiagente.

En las dos, el centro es el **harness** que controla al agente: contexto, herramientas, permisos y verificación, con supervisión humana.

**Todo con herramientas abiertas y capas gratuitas, sin licencias:** [OpenCode](https://opencode.ai) como agente de código, modelos gratuitos de OpenCode Zen, Groq y OpenRouter, Python con [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) para construir los agentes, GitHub y GitHub Actions. **Solo datos de prueba:** ningún laboratorio usa información institucional.

## Cómo está organizada cada sesión

| Carpeta | Para qué |
|---|---|
| `demo/` | Lo que la docente muestra en vivo (desde la sesión 2) |
| `laboratorio/` | El ejercicio de la sesión, con pruebas automáticas |
| `autonomo/` | Trabajo para antes de la siguiente sesión |
| `proyectos/` | Proyectos de práctica con datos sintéticos que se reutilizan en varias sesiones |

Las presentaciones se publican en `slides/pdf/` después de cada sesión.

## Preparación del entorno (una sola vez)

Siga [`preparacion/README.md`](preparacion/README.md) y verifique su máquina:

```bash
python preparacion/verificar_entorno.py --probar-modelo
```

## Antes de cada sesión: actualizar el material

En la carpeta del curso, con el entorno activado:

```bash
git pull
python -m pip install -r requirements.txt
```

Si `git pull` dice *"Your local changes would be overwritten"*, guarde sus cambios, actualice y recupérelos:

```bash
git stash
git pull
git stash pop
```

Su repositorio de práctica (`practica-indicadores`) no se vuelve a crear: conserva sus correcciones y se sigue usando.

## Cronograma

Proyecto aplicado **individual o en pareja**: cada persona elige un caso del [banco de casos](proyecto-final/casos/README.md) y convierte el agente de ejemplo de la plantilla ([`proyecto-final/`](proyecto-final/README.md)) en un agente para ese caso, con ayuda de OpenCode. Cada clase que falta tiene tiempo de taller. **Enunciado, fechas y rúbrica: [`TRABAJO_FINAL.md`](TRABAJO_FINAL.md).**

| Sesión | Tema | Dirección | Hito |
|---|---|---|---|
| 1 | **Conceptual.** Agentes en general, agentes en el SDLC y el SDLC de un agente; bondades, límites y riesgos; las herramientas del curso | Las dos | — |
| 2 | **Práctica.** El ciclo del agente en código; OpenCode lleva un reporte de error de punta a punta con aprobación humana; elección del caso | Las dos | **Hito 1:** caso elegido |
| 3 | El harness I: instrucciones y contexto, en las dos direcciones. `AGENTS.md` en OpenCode; el agente como grafo de **LangGraph** y sus instrucciones | 1 y 2 | — |
| 4 | El harness II: herramientas y MCP, permisos y aprobación humana (`interrupt` de LangGraph); arquitecturas multiagente | 1 y 2 | **Hito 2:** harness diseñado |
| 5 | De la historia de usuario a la especificación y al plan con agentes de código; herramientas del agente producto | 1 y 2 | Enunciado del trabajo final |
| 6 | El equipo de agentes por dentro (la plantilla): supervisor, agentes y aprobación humana; pruebas generadas y revisión humana · **taller** | 2 | — |
| 7 | Evaluación (casos, criterios y pruebas en GitHub Actions) y operación segura (inyección de instrucciones, información sensible, costos) · **taller** | 2 | — |
| 8 | **Taller final** y hoja de ruta de adopción | Las dos | **Entrega del trabajo final** (esa noche) |

Se recomienda conocimiento básico de Python y Git.

## Proyectos de práctica

[`proyectos/indicadores`](proyectos/indicadores) calcula indicadores académicos (aprobación, promedio ponderado, deserción) con datos sintéticos. Para practicar sobre un repositorio git con historial:

```bash
python proyectos/crear_repositorio.py ../practica-indicadores
```

## Material de referencia

Lecturas opcionales por sesión en [`REFERENCIAS.md`](REFERENCIAS.md).
