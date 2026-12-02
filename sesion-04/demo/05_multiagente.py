"""Demo 5 · Una arquitectura multiagente con LangGraph: un supervisor y dos agentes.

Cada agente es un agente completo (su propio ciclo modelo ⇄ herramientas). El equipo es OTRO
grafo, donde cada agente es un nodo y un supervisor decide quién trabaja después:

                 ┌──────────────► analista ───┐   consulta cifras con herramientas
    START → supervisor                         │
                 ▲   └──────────► redactor ───┤   redacta el informe con esas cifras
                 └────────────────────────────┘
                 └── "FIN" ──► END

Ideas clave:
  - Un agente por responsabilidad, cada uno con SUS instrucciones y SUS herramientas (el redactor no tiene ninguna).
  - Al estado compartido solo llega la respuesta final de cada agente, no sus pasos internos.
  - Cada agente recibe un "tablero": la petición y lo que ya hizo el equipo.
  - El supervisor es un nodo más: decide el siguiente nodo (aquí con salida estructurada).

Uso:
    python sesion-04/demo/05_multiagente.py --simulado
    python sesion-04/demo/05_multiagente.py --dibujar
    python sesion-04/demo/05_multiagente.py "Prepara un informe sobre la deserción de la cohorte 2021-1 en 2026-1"
"""
import argparse
from typing import Literal

from langchain.agents import create_agent
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langgraph.graph import END, START, MessagesState, StateGraph
from pydantic import BaseModel, Field

from comun import modelo
from herramientas_a_fondo import crear_herramientas

PREGUNTA = "Prepara un informe breve sobre la aprobación de Cálculo I en 2025-2 y 2026-1."

INSTRUCCIONES_ANALISTA = """Eres el analista de datos del equipo. Consultas cifras con tus herramientas y
respondes SOLO con las cifras encontradas, en una o dos líneas, como porcentajes con un decimal.
Nunca inventes una cifra. Si no hay datos, dilo."""

INSTRUCCIONES_REDACTOR = """Eres el redactor del equipo. Con las cifras que ya consultó el analista,
escribes un informe breve en Markdown: un título, dos o tres viñetas y una conclusión de una línea.
No tienes herramientas: nunca agregues cifras que el analista no haya dado."""

INSTRUCCIONES_SUPERVISOR = """Eres el supervisor de un equipo con dos agentes:
- analista: consulta cifras de indicadores académicos con herramientas.
- redactor: redacta el informe final con las cifras que ya consultó el analista.
Mira la conversación y decide quién trabaja ahora. Responde FIN cuando ya exista el informe del redactor,
o si la petición no tiene que ver con indicadores académicos."""


# ─────────────────────────── El estado compartido del equipo ───────────────────────────

class Equipo(MessagesState):
    siguiente: str  # lo decide el supervisor


class Decision(BaseModel):
    """La decisión del supervisor."""
    siguiente: Literal["analista", "redactor", "FIN"] = Field(description="Quién trabaja ahora")
    motivo: str = Field(description="Por qué, en una frase")


def tablero(estado: Equipo) -> list:
    """Lo que ve cada agente: la petición y el trabajo que ya hizo el equipo, en un solo mensaje."""
    peticion = estado["messages"][0].content
    hecho = [m.content for m in estado["messages"][1:]]
    texto = f"Petición: {peticion}"
    if hecho:
        texto += "\n\nTrabajo del equipo hasta ahora:\n" + "\n\n".join(hecho)
    return [HumanMessage(texto)]


def construir_equipo(llm_supervisor, analista, redactor):
    # El SUPERVISOR: un nodo que mira la conversación y elige el siguiente nodo.
    decisor = llm_supervisor.with_structured_output(Decision, method="function_calling")

    def supervisor(estado: Equipo) -> dict:
        d = decisor.invoke([SystemMessage(INSTRUCCIONES_SUPERVISOR)] + tablero(estado))
        print(f"[supervisor] → {d.siguiente}   ({d.motivo})")
        return {"siguiente": d.siguiente}

    # Cada AGENTE es un nodo que ejecuta su propio grafo y devuelve solo su respuesta final.
    def como_nodo(nombre: str, agente):
        def nodo(estado: Equipo) -> dict:
            resultado = agente.invoke({"messages": tablero(estado)}, {"recursion_limit": 10})
            for m in resultado["messages"][1:-1]:  # sus pasos internos, solo para mostrarlos
                if isinstance(m, AIMessage):
                    for t in m.tool_calls:
                        print(f"   [{nombre}] ACTUAR   {t['name']}({t['args']})")
                elif isinstance(m, ToolMessage):
                    print(f"   [{nombre}] OBSERVAR {m.content}")
            final = resultado["messages"][-1].content
            print(f"[{nombre}] RESPONDE\n{final}\n")
            return {"messages": [AIMessage(f"[{nombre}] {final}")]}
        return nodo

    def despues_del_supervisor(estado: Equipo) -> Literal["analista", "redactor", "__end__"]:
        return END if estado["siguiente"] == "FIN" else estado["siguiente"]

    grafo = StateGraph(Equipo)
    grafo.add_node("supervisor", supervisor)
    grafo.add_node("analista", como_nodo("analista", analista))
    grafo.add_node("redactor", como_nodo("redactor", redactor))
    grafo.add_edge(START, "supervisor")
    grafo.add_conditional_edges("supervisor", despues_del_supervisor, ["analista", "redactor", END])
    grafo.add_edge("analista", "supervisor")   # cada agente le devuelve el control al supervisor
    grafo.add_edge("redactor", "supervisor")
    return grafo.compile()


# ─────────────────── Modelos simulados (para ensayar sin red ni llave) ───────────────────

class Simulado(BaseChatModel):
    """Un modelo guionado según el rol: supervisor, analista o redactor."""
    rol: str

    @property
    def _llm_type(self) -> str:
        return "simulado"

    def bind_tools(self, tools, **kwargs):
        return self

    def with_structured_output(self, schema, **kwargs):  # el supervisor simulado sigue una regla fija
        def decidir(mensajes):
            texto = mensajes[-1].content
            if "[analista]" not in texto:
                return Decision(siguiente="analista", motivo="todavía no hay cifras")
            if "[redactor]" not in texto:
                return Decision(siguiente="redactor", motivo="ya hay cifras; falta el informe")
            return Decision(siguiente="FIN", motivo="el informe está listo")
        from langchain_core.runnables import RunnableLambda
        return RunnableLambda(decidir)

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        observaciones = [m for m in messages if isinstance(m, ToolMessage)]
        if self.rol == "analista" and not observaciones:
            r = AIMessage(content="", tool_calls=[
                {"name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I", "periodo": p}, "id": f"sim-{p}"}
                for p in ("2025-2", "2026-1")])
        elif self.rol == "analista":
            a, b = (float(o.content) for o in observaciones[-2:])
            r = AIMessage(f"Cálculo I: {a:.1%} de aprobación en 2025-2 y {b:.1%} en 2026-1.")
        else:
            cifras = messages[-1].content.split("[analista] ")[1].split("\n")[0]
            r = AIMessage("## Aprobación de Cálculo I\n\n- " + cifras +
                          "\n- La tasa bajó entre los dos periodos.\n\n**Conclusión:** conviene revisar qué cambió en 2026-1.")
        return ChatResult(generations=[ChatGeneration(message=r)])


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pregunta", nargs="?", default=PREGUNTA)
    p.add_argument("--simulado", action="store_true", help="sin red: modelos guionados")
    p.add_argument("--dibujar", action="store_true", help="imprime el grafo del equipo en Mermaid")
    a = p.parse_args()
    simulado = a.simulado or a.dibujar

    llm = (lambda rol: Simulado(rol=rol)) if simulado else (lambda rol: modelo())
    analista = create_agent(llm("analista"), crear_herramientas(), system_prompt=INSTRUCCIONES_ANALISTA)
    redactor = create_agent(llm("redactor"), [], system_prompt=INSTRUCCIONES_REDACTOR)
    equipo = construir_equipo(llm("supervisor"), analista, redactor)

    if a.dibujar:
        print(equipo.get_graph().draw_mermaid())
        return
    print(f"Petición: {a.pregunta}\n")
    equipo.invoke({"messages": [HumanMessage(a.pregunta)], "siguiente": ""}, {"recursion_limit": 12})


if __name__ == "__main__":
    main()
