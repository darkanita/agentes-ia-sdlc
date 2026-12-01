"""Demo 4 · El atajo: create_agent con un middleware de aprobación humana.

Lo mismo que la demo 3, sin armar el grafo a mano. HumanInTheLoopMiddleware pausa el agente
antes de ejecutar las herramientas que usted indique, y se reanuda con una decisión:
approve (aprobar), reject (rechazar) o edit (cambiar los argumentos antes de ejecutar).

Uso:
    python sesion-04/demo/04_create_agent_hitl.py --simulado
    python sesion-04/demo/04_create_agent_hitl.py --simulado --rechazar
"""
import argparse
import asyncio
from pathlib import Path

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from comun import INSTRUCCIONES, PROYECTO, herramientas_mcp, modelo, mostrar, solo_lectura

PREGUNTA = "Consulta la tasa de aprobación de Cálculo I en 2026-1 y guarda un reporte con el resultado."


async def main(a) -> None:
    async with herramientas_mcp(a.rol, a.proyecto) as tools:
        agente = create_agent(
            modelo(a.simulado), tools,
            system_prompt=a.instrucciones.read_text(encoding="utf-8"),
            # Pausar antes de cada herramienta que no sea de solo lectura.
            middleware=[HumanInTheLoopMiddleware(interrupt_on={t.name: True for t in tools if not solo_lectura(t)})],
            checkpointer=InMemorySaver(),
        )
        config = {"configurable": {"thread_id": "demo-4"}, "recursion_limit": 12}
        entrada = {"messages": [HumanMessage(a.pregunta)]}
        while True:
            pausa = None
            async for paso in agente.astream(entrada, config, stream_mode="updates"):
                mostrar(paso)
                if "__interrupt__" in paso:
                    pausa = paso["__interrupt__"][0].value
            if pausa is None:
                break
            print("\n⏸  PAUSA ·", pausa["action_requests"][0]["description"].splitlines()[0])
            for pedido in pausa["action_requests"]:
                print(f"     {pedido['name']}({pedido['args']})")
            if a.aprobar or a.rechazar:
                respuesta = "s" if a.aprobar else "n"
                print(f"   ¿Aprueba? (s/n): {respuesta}")
            else:
                respuesta = await asyncio.to_thread(input, "   ¿Aprueba? (s/n): ")
            print()
            # Una decisión por cada acción pendiente, en el mismo orden.
            tipo = "approve" if respuesta.strip().lower().startswith("s") else "reject"
            decisiones = [{"type": tipo} if tipo == "approve" else
                          {"type": "reject", "message": "La persona rechazó esta acción. No se ejecutó."}
                          for _ in pausa["action_requests"]]
            entrada = Command(resume={"decisions": decisiones})


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pregunta", nargs="?", default=PREGUNTA)
    p.add_argument("--rol", default="analista")
    p.add_argument("--simulado", action="store_true")
    p.add_argument("--aprobar", action="store_true")
    p.add_argument("--rechazar", action="store_true")
    p.add_argument("--instrucciones", type=Path, default=INSTRUCCIONES)
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    a = p.parse_args()
    a.proyecto = a.proyecto.expanduser().resolve()
    asyncio.run(main(a))
