# Lo que vimos y qué sigue

Resumen del curso **Fundamentos de agentes de IA y sistemas multiagente** y rutas para seguir aprendiendo. Todo lo del curso sigue en este repositorio.

## Lo que vimos, sesión por sesión

| Sesión | Tema | Lo que construimos o practicamos |
|---|---|---|
| 1 | **Qué es un agente** | Un modelo con herramientas que razona, actúa y observa en un ciclo. En qué se diferencia de un chat y de un flujo fijo. Las dos direcciones del curso: agentes de código **en** el ciclo de vida del software y el ciclo de vida **de** un producto agéntico. Bondades, límites y riesgos |
| 2 | **Primera práctica** | Entorno virtual de Python. El ciclo razonar → actuar → observar en código. OpenCode de punta a punta: de un reporte de error a la corrección, con aprobación humana |
| 3 | **Instrucciones y contexto** | `AGENTS.md` e instrucciones por rol. LangGraph: estado, nodos, aristas y herramientas; tres formas del mismo agente |
| 4 | **El harness: herramientas y permisos** | Herramientas de lectura y de escritura, permisos por rol, servidor MCP y lo que MCP no resuelve solo. Aprobación humana con `interrupt`. Equipo multiagente con supervisor y el notebook de la sucursal bancaria |
| 5 | **Primero qué, después cómo** | Historia con criterios de aceptación, SPEC con preguntas abiertas y PLAN en tareas pequeñas. Comandos propios de OpenCode (`/spec`, `/plan`, `/tarea`, `/revisar`), pruebas primero y revisión humana |
| 6 | **El producto agéntico** | La plantilla multiagente (supervisor, consultas y acciones con aprobación). Una herramienta nueva en cinco cambios y cómo revisar las pruebas que genera el agente. Un agente con RAG sobre ChromaDB que cita la fuente |
| 7 | **RAG por dentro** | Troceo, tokens, embeddings con un modelo open source, base vectorial, recuperación con umbral, respuesta con citas y evaluación (acierto@k, MRR) |
| 8 | **Entrega** | Su agente de punta a punta, verificado y entregado |

## Las ideas que se llevan

1. **Lo más simple que funcione.** Un agente es un modelo, unas herramientas y un ciclo. A veces un flujo fijo basta; agregue autonomía solo cuando haga falta.
2. **Lo que el agente sabe y puede hacer se lo damos por escrito.** Instrucciones (`AGENTS.md`) y harness: herramientas, permisos, límites y manejo de errores.
3. **Leer sin preguntar, cambiar con permiso.** Las herramientas de escritura pasan por aprobación humana.
4. **Una instrucción no es un permiso.** "No borres nada" en un prompt no impide borrar; quitarle la herramienta, sí.
5. **Primero qué y por qué, después cómo.** Historia, SPEC y PLAN antes de pedirle código al agente.
6. **El agente escribe las pruebas; usted decide si sirven.** Si borra el código y ninguna prueba falla, la prueba no sirve.
7. **RAG: responder con documentos y citar.** Lo que no está en los documentos no se inventa, y la recuperación se mide antes de cambiarla.
8. **Herramientas gratuitas y datos inventados.** Se puede aprender y prototipar todo esto sin pagar y sin exponer datos reales.

## Qué sigue: rutas para seguir aprendiendo

Los recursos están en inglés y son gratuitos (algunos piden una cuenta).

### Ruta 1 · Agentes y LangGraph a fondo
- **[Introduction to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph)** (LangChain Academy): el curso oficial de LangGraph, gratuito, con notebooks. Profundiza en estado, memoria, subgrafos, human in the loop y agentes de investigación.
- **[Hugging Face Agents Course](https://huggingface.co/learn/agents-course)**: gratuito y con certificación. Compara smolagents, LlamaIndex y LangGraph, y termina con un proyecto evaluado.
- **[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)** (Anthropic): el artículo de referencia sobre cuándo usar flujos y cuándo agentes, y los patrones más comunes.

### Ruta 2 · RAG y evaluación
- **[Sentence Transformers](https://sbert.net)** y **[Chroma](https://docs.trychroma.com)**: la documentación de lo que usamos en la sesión 7.
- **[MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard)**: para elegir un modelo de embeddings según idioma, tarea y tamaño.
- **[Ragas](https://github.com/vibrantlabsai/ragas)**: para evaluar un RAG completo (fidelidad de la respuesta, precisión y cobertura del contexto), más allá del acierto@k.

### Ruta 3 · Seguridad de agentes
- **[OWASP GenAI Security Project](https://genai.owasp.org)**: el Top 10 para aplicaciones con LLM y el **Top 10 para aplicaciones agénticas** (diciembre de 2025), con riesgos y mitigaciones.
- **[Model Context Protocol](https://modelcontextprotocol.io)**: la especificación, con su sección de seguridad y confianza.

### Ruta 4 · Agentes de código en su trabajo
- **[Documentación de OpenCode](https://opencode.ai/docs)**: agentes propios, comandos, permisos y MCP.
- Lleve a su equipo lo que escribió en la **hoja de ruta** de `USO_DE_IA.md`: empiece con una tarea pequeña, con SPEC, pruebas y revisión humana.

## Retos para practicar con su trabajo final

| Reto | Qué aprende |
|---|---|
| Exponer sus herramientas en un **servidor MCP** (como en la sesión 4) y usarlas desde OpenCode | Una herramienta, varios clientes; permisos en el servidor |
| Agregar **RAG** con documentos inventados de su caso y su tabla de evaluación | Troceo, umbral y medición con sus propios datos |
| **Evaluar con el modelo real**: 10 peticiones con la respuesta esperada y cuántas acierta | La diferencia entre la demo simulada y el modelo de verdad |
| **Memoria persistente**: cambiar `InMemorySaver` por un checkpointer en disco | Conversaciones que sobreviven a un reinicio |
| **Integración continua**: el workflow de GitHub Actions que corre `pytest` en cada push | Que las pruebas se ejecuten solas, sin depender de que alguien se acuerde |

¡Gracias por el curso!
