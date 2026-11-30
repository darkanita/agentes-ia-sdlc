"""Demo 2 · El agente de la sesión 2, ahora como un grafo de LangGraph.

Es el mismo ciclo razonar → actuar → observar, pero dibujado como un grafo:

      START → [modelo] ──¿pidió herramientas?── sí → [herramientas] ─┐
                  ▲                         └── no → END            │
                  └─────────────────────────────────────────────────┘

Uso:
    python sesion-03/demo/02_agente_langgraph.py --simulado
    python sesion-03/demo/02_agente_langgraph.py "¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?"
    python sesion-03/demo/02_agente_langgraph.py --instrucciones sesion-03/demo/instrucciones/v1_minimas.md "..."
    python sesion-03/demo/02_agente_langgraph.py --dibujar
"""
import argparse
from pathlib import Path
from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.errors import GraphRecursionError
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

from comun import PROYECTO, herramientas, modelo, mostrar

AQUI = Path(__file__).resolve().parent
MAX_PASOS = 12  # límite de pasos del grafo: un control del harness


def construir(llm, tools, instrucciones: str):
    """Arma y compila el grafo del agente."""
    # El modelo necesita saber qué herramientas existen: bind_tools le pasa sus descripciones.
    llm_con_herramientas = llm.bind_tools(tools)

    # NODO 1 · razonar: le mandamos al modelo las instrucciones + toda la conversación.
    # MessagesState ya trae una lista "messages"; lo que devolvemos se AGREGA a esa lista.
    def nodo_modelo(estado: MessagesState) -> dict:
        respuesta = llm_con_herramientas.invoke([SystemMessage(instrucciones)] + estado["messages"])
        return {"messages": [respuesta]}

    # NODO 2 · actuar y observar: ToolNode ejecuta las herramientas que el modelo pidió
    # y agrega cada resultado como un mensaje. handle_tool_errors=True: un error vuelve
    # al modelo como observación en lugar de tumbar el programa (igual que en el laboratorio 1).
    nodo_herramientas = ToolNode(tools, handle_tool_errors=True)

    # ARISTA CONDICIONAL · ¿el último mensaje pide herramientas? Si no, terminamos.
    def decidir(estado: MessagesState) -> Literal["herramientas", "__end__"]:
        return "herramientas" if estado["messages"][-1].tool_calls else END

    grafo = StateGraph(MessagesState)
    grafo.add_node("modelo", nodo_modelo)
    grafo.add_node("herramientas", nodo_herramientas)
    grafo.add_edge(START, "modelo")
    grafo.add_conditional_edges("modelo", decidir, ["herramientas", END])
    grafo.add_edge("herramientas", "modelo")   # después de observar, vuelve a razonar: el ciclo
    return grafo.compile()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pregunta", nargs="?", default="¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?")
    p.add_argument("--simulado", action="store_true", help="sin red: un LLM guionado")
    p.add_argument("--instrucciones", type=Path, default=AQUI / "instrucciones" / "v2_harness.md")
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    p.add_argument("--dibujar", action="store_true", help="imprime el grafo en formato Mermaid")
    a = p.parse_args()

    agente = construir(modelo(a.simulado or a.dibujar), herramientas(a.proyecto.expanduser().resolve()),
                       a.instrucciones.read_text(encoding="utf-8"))
    if a.dibujar:
        print(agente.get_graph().draw_mermaid())
        return

    print(f"Pregunta: {a.pregunta}\nInstrucciones: {a.instrucciones.name}\n")
    try:
        # stream(..., stream_mode="updates") devuelve, paso a paso, lo que cambió cada nodo.
        for paso in agente.stream({"messages": [HumanMessage(a.pregunta)]},
                                  {"recursion_limit": MAX_PASOS}, stream_mode="updates"):
            mostrar(paso)
    except GraphRecursionError:
        print(f"\nSe detuvo: más de {MAX_PASOS} pasos (el límite es un control del harness).")


if __name__ == "__main__":
    main()
