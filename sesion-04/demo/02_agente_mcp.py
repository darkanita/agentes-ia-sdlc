"""Demo 2 · El agente de la sesión 3, con sus herramientas servidas por MCP.

El grafo es EXACTAMENTE el de la sesión 3 (modelo ⇄ herramientas). Lo único que cambia
es de dónde salen las herramientas: ya no las escribimos con @tool; las pide al servidor MCP,
y el servidor solo le entrega las que su rol tiene permitidas.

Uso:
    python sesion-04/demo/02_agente_mcp.py --simulado
    python sesion-04/demo/02_agente_mcp.py --simulado --rol coordinador "¿Cuál es el promedio del estudiante E10001?"
    python sesion-04/demo/02_agente_mcp.py --proyecto ../practica-indicadores "¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?"
"""
import argparse
import asyncio
from pathlib import Path
from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

from comun import INSTRUCCIONES, PROYECTO, herramientas_mcp, modelo, mostrar, solo_lectura

MAX_PASOS = 12


def construir(llm, tools, instrucciones: str):
    """El mismo grafo de la sesión 3 (sesion-03/demo/02_agente_langgraph.py)."""
    llm_con_herramientas = llm.bind_tools(tools)

    async def nodo_modelo(estado: MessagesState) -> dict:  # async: las herramientas MCP lo son
        respuesta = await llm_con_herramientas.ainvoke([SystemMessage(instrucciones)] + estado["messages"])
        return {"messages": [respuesta]}

    def decidir(estado: MessagesState) -> Literal["herramientas", "__end__"]:
        return "herramientas" if estado["messages"][-1].tool_calls else END

    grafo = StateGraph(MessagesState)
    grafo.add_node("modelo", nodo_modelo)
    grafo.add_node("herramientas", ToolNode(tools, handle_tool_errors=True))
    grafo.add_edge(START, "modelo")
    grafo.add_conditional_edges("modelo", decidir, ["herramientas", END])
    grafo.add_edge("herramientas", "modelo")
    return grafo.compile()


async def main(a) -> None:
    async with herramientas_mcp(a.rol, a.proyecto) as tools:
        print(f"Rol: {a.rol} · el servidor MCP entregó {len(tools)} herramientas:")
        for t in tools:
            print(f"  - {t.name:<20} {'lectura' if solo_lectura(t) else 'ESCRITURA'}")
        print(f"\nPregunta: {a.pregunta}\n")

        agente = construir(modelo(a.simulado), tools, a.instrucciones.read_text(encoding="utf-8"))
        async for paso in agente.astream({"messages": [HumanMessage(a.pregunta)]},
                                         {"recursion_limit": MAX_PASOS}, stream_mode="updates"):
            mostrar(paso)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pregunta", nargs="?", default="¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?")
    p.add_argument("--rol", default="analista", help="analista o coordinador")
    p.add_argument("--simulado", action="store_true", help="sin red: un LLM guionado")
    p.add_argument("--instrucciones", type=Path, default=INSTRUCCIONES)
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    a = p.parse_args()
    a.proyecto = a.proyecto.expanduser().resolve()
    asyncio.run(main(a))
