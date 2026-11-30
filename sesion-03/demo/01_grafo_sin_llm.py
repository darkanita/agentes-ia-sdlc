"""Demo 1 · Un grafo de LangGraph SIN inteligencia artificial.

Antes de meter un modelo, veamos las piezas de LangGraph con algo que ya conocemos:
decidir si una nota aprueba (escala de 0.0 a 5.0, se aprueba con 3.0 o más).

  estado  → un diccionario que viaja por el grafo; cada nodo lo lee y devuelve lo que cambia
  nodo    → una función normal de Python
  arista  → "después de este nodo, sigue este otro"
  arista condicional → una función que mira el estado y decide a qué nodo ir

Uso:
    python sesion-03/demo/01_grafo_sin_llm.py
    python sesion-03/demo/01_grafo_sin_llm.py --dibujar     # el grafo en formato Mermaid
"""
import sys
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph


# 1. El ESTADO: qué información viaja por el grafo.
class Estado(TypedDict):
    nota: float
    resultado: str
    mensaje: str


# 2. Los NODOS: funciones que reciben el estado y devuelven SOLO lo que cambian.
def validar(estado: Estado) -> dict:
    if not 0.0 <= estado["nota"] <= 5.0:
        return {"resultado": "invalida"}
    return {"resultado": "valida"}


def aprobado(estado: Estado) -> dict:
    return {"mensaje": f"{estado['nota']} → aprueba"}


def reprobado(estado: Estado) -> dict:
    return {"mensaje": f"{estado['nota']} → reprueba"}


def rechazar(estado: Estado) -> dict:
    return {"mensaje": f"{estado['nota']} → nota fuera de la escala 0.0 a 5.0"}


# 3. La ARISTA CONDICIONAL: mira el estado y devuelve el nombre del siguiente nodo.
def decidir(estado: Estado) -> Literal["aprobado", "reprobado", "rechazar"]:
    if estado["resultado"] == "invalida":
        return "rechazar"
    return "aprobado" if estado["nota"] >= 3.0 else "reprobado"


# 4. Armar el grafo: nodos + aristas, y compilarlo.
grafo = StateGraph(Estado)
grafo.add_node("validar", validar)
grafo.add_node("aprobado", aprobado)
grafo.add_node("reprobado", reprobado)
grafo.add_node("rechazar", rechazar)

grafo.add_edge(START, "validar")                                   # empieza en validar
grafo.add_conditional_edges("validar", decidir, ["aprobado", "reprobado", "rechazar"])
grafo.add_edge("aprobado", END)                                     # y termina
grafo.add_edge("reprobado", END)
grafo.add_edge("rechazar", END)

app = grafo.compile()                                               # listo para ejecutar


if __name__ == "__main__":
    if "--dibujar" in sys.argv:
        print(app.get_graph().draw_mermaid())
        sys.exit()
    # 5. Ejecutarlo: invoke recibe el estado inicial y devuelve el estado final.
    for nota in [4.2, 3.0, 2.9, 7.0]:
        final = app.invoke({"nota": nota, "resultado": "", "mensaje": ""})
        print(final["mensaje"])
