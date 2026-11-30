"""Demo 3 · El mismo agente con el atajo create_agent de LangChain.

create_agent arma por dentro el mismo grafo de la demo 2 (nodos "model" y "tools").
Es lo que se usa en la práctica cuando el ciclo estándar basta; cuando no basta
(aprobación humana, varios agentes, pasos propios), se arma el grafo a mano.

Uso:
    python sesion-03/demo/03_create_agent.py --simulado
    python sesion-03/demo/03_create_agent.py "Compara la deserción de la cohorte 2021-1 entre los programas en 2026-1"
    python sesion-03/demo/03_create_agent.py --dibujar
"""
import argparse
from pathlib import Path

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

from comun import herramientas, modelo, mostrar

AQUI = Path(__file__).resolve().parent

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("pregunta", nargs="?", default="¿Cuál fue la tasa de aprobación de Cálculo I en 2026-1?")
    p.add_argument("--simulado", action="store_true")
    p.add_argument("--dibujar", action="store_true")
    a = p.parse_args()

    agente = create_agent(
        modelo(a.simulado or a.dibujar),
        herramientas(),
        system_prompt=(AQUI / "instrucciones" / "v2_harness.md").read_text(encoding="utf-8"),
    )
    if a.dibujar:
        print(agente.get_graph().draw_mermaid())
    else:
        for paso in agente.stream({"messages": [HumanMessage(a.pregunta)]}, {"recursion_limit": 12}, stream_mode="updates"):
            mostrar(paso)
