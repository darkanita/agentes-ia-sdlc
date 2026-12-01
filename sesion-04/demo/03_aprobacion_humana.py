"""Demo 3 · Aprobación humana con interrupt() de LangGraph.

Al grafo de la demo 2 le agregamos un nodo `aprobar`. Si el modelo pide una herramienta
que NO es de solo lectura, el grafo se PAUSA, muestra qué va a hacer y espera a una persona:

      START → [modelo] ──solo lectura──▶ [herramientas] ──▶ [modelo] ...
                  │
                  └──escritura──▶ [aprobar] ── interrupt() ⏸ ──┬─ sí → [herramientas]
                                                               └─ no → [modelo] ("la persona rechazó")

Para pausar y continuar, el grafo guarda su estado en un checkpointer (aquí, en memoria),
identificado por un thread_id: así sabe dónde retomar.

Uso:
    python sesion-04/demo/03_aprobacion_humana.py --simulado                 # le pregunta a usted
    python sesion-04/demo/03_aprobacion_humana.py --simulado --rechazar      # sin preguntar: rechaza
    python sesion-04/demo/03_aprobacion_humana.py --proyecto ../practica-indicadores
"""
import argparse
import asyncio
from pathlib import Path
from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.types import Command, interrupt

from comun import INSTRUCCIONES, PROYECTO, herramientas_mcp, modelo, mostrar, solo_lectura

MAX_PASOS = 12
PREGUNTA = "Consulta la tasa de aprobación de Cálculo I en 2026-1 y guarda un reporte con el resultado."


def construir(llm, tools, instrucciones: str):
    # Qué requiere aprobación: lo decide el harness, con la pista que da el servidor (readOnlyHint).
    sensibles = {t.name for t in tools if not solo_lectura(t)}
    llm_con_herramientas = llm.bind_tools(tools)

    async def nodo_modelo(estado: MessagesState) -> dict:
        respuesta = await llm_con_herramientas.ainvoke([SystemMessage(instrucciones)] + estado["messages"])
        return {"messages": [respuesta]}

    # ARISTA CONDICIONAL · ahora con tres salidas.
    def decidir(estado: MessagesState) -> Literal["herramientas", "aprobar", "__end__"]:
        llamadas = estado["messages"][-1].tool_calls
        if not llamadas:
            return END
        if any(t["name"] in sensibles for t in llamadas):
            return "aprobar"
        return "herramientas"

    # NODO NUEVO · aprobar. interrupt() detiene el grafo y entrega este diccionario a quien lo ejecuta.
    # Cuando se reanuda con Command(resume=...), el nodo vuelve a empezar e interrupt() devuelve ese valor.
    def nodo_aprobar(estado: MessagesState) -> Command[Literal["herramientas", "modelo"]]:
        llamadas = estado["messages"][-1].tool_calls
        aprobado = interrupt({"acciones": [{"herramienta": t["name"], "argumentos": t["args"]} for t in llamadas]})
        if aprobado:
            return Command(goto="herramientas")
        # Rechazo: NO se ejecuta nada. Cada llamada recibe una observación que lo dice.
        rechazos = [ToolMessage("La persona rechazó esta acción. No se ejecutó.", tool_call_id=t["id"], name=t["name"])
                    for t in llamadas]
        return Command(goto="modelo", update={"messages": rechazos})

    grafo = StateGraph(MessagesState)
    grafo.add_node("modelo", nodo_modelo)
    grafo.add_node("aprobar", nodo_aprobar)
    grafo.add_node("herramientas", ToolNode(tools, handle_tool_errors=True))
    grafo.add_edge(START, "modelo")
    grafo.add_conditional_edges("modelo", decidir, ["herramientas", "aprobar", END])
    grafo.add_edge("herramientas", "modelo")
    return grafo.compile(checkpointer=InMemorySaver())  # sin checkpointer no se puede pausar


async def main(a) -> None:
    async with herramientas_mcp(a.rol, a.proyecto) as tools:
        agente = construir(modelo(a.simulado or a.dibujar), tools, a.instrucciones.read_text(encoding="utf-8"))
        if a.dibujar:
            print(agente.get_graph().draw_mermaid())
            return
        print(f"Pregunta: {a.pregunta}\n")

        config = {"configurable": {"thread_id": "demo-3"}, "recursion_limit": MAX_PASOS}
        entrada = {"messages": [HumanMessage(a.pregunta)]}
        while True:
            pausa = None
            async for paso in agente.astream(entrada, config, stream_mode="updates"):
                mostrar(paso)
                if "__interrupt__" in paso:
                    pausa = paso["__interrupt__"][0].value
            if pausa is None:
                break  # terminó sin pedir nada más

            print("\n⏸  PAUSA · el agente quiere ejecutar:")
            for acc in pausa["acciones"]:
                print(f"     {acc['herramienta']}({acc['argumentos']})")
            if a.aprobar or a.rechazar:
                respuesta = "s" if a.aprobar else "n"
                print(f"   ¿Aprueba? (s/n): {respuesta}")
            else:
                respuesta = await asyncio.to_thread(input, "   ¿Aprueba? (s/n): ")
            print()
            # Reanudar: el mismo thread_id + Command(resume=...). El grafo sigue donde se detuvo.
            entrada = Command(resume=respuesta.strip().lower().startswith("s"))  # True o False


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pregunta", nargs="?", default=PREGUNTA)
    p.add_argument("--rol", default="analista")
    p.add_argument("--simulado", action="store_true", help="sin red: un LLM guionado")
    p.add_argument("--aprobar", action="store_true", help="aprueba sin preguntar")
    p.add_argument("--rechazar", action="store_true", help="rechaza sin preguntar")
    p.add_argument("--dibujar", action="store_true", help="imprime el grafo en formato Mermaid")
    p.add_argument("--instrucciones", type=Path, default=INSTRUCCIONES)
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    a = p.parse_args()
    a.proyecto = a.proyecto.expanduser().resolve()
    asyncio.run(main(a))
