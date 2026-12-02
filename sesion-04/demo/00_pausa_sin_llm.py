"""Demo 0 · Pausar un grafo para que una persona decida, SIN inteligencia artificial.

El mismo tipo de grafo de la sesión 3 (sesion-03/demo/01_grafo_sin_llm.py), con una novedad:
antes de registrar una nota, el grafo se DETIENE y le pregunta a una persona.

    START → validar ── válida ──→ confirmar ⏸ ── sí ──→ registrar → END
                 │                     └──────── no ──→ cancelar  → END
                 └──── inválida ──→ rechazar → END

Piezas nuevas (las mismas que usa el agente de la demo 3):
  interrupt(valor)      → detiene el grafo y le entrega `valor` a quien lo está ejecutando
  checkpointer          → guarda el estado en cada paso, para poder retomar después
  thread_id             → el nombre de la conversación que se pausó (puede haber varias)
  Command(resume=...)   → retoma la conversación con la respuesta de la persona

Uso:
    python sesion-04/demo/00_pausa_sin_llm.py              # nota 3.5, le pregunta a usted
    python sesion-04/demo/00_pausa_sin_llm.py 4.8
    python sesion-04/demo/00_pausa_sin_llm.py 7            # inválida: no pregunta nada
    python sesion-04/demo/00_pausa_sin_llm.py --dibujar
"""
import sys
from typing import Literal, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

REGISTRO: list[str] = []  # "la base de datos": lo que de verdad cambia en el mundo


# 1. El ESTADO
class Estado(TypedDict):
    estudiante: str
    nota: float
    valida: bool
    aprobado: bool
    mensaje: str


# 2. Los NODOS
def validar(estado: Estado) -> dict:
    return {"valida": 0.0 <= estado["nota"] <= 5.0}


def confirmar(estado: Estado) -> dict:
    print("   [confirmar] entrando al nodo")  # observe cuántas veces se imprime
    # ⏸ Aquí el grafo se detiene. Cuando se retome, interrupt() devuelve la respuesta de la persona.
    respuesta = interrupt(f"¿Registrar la nota {estado['nota']} para {estado['estudiante']}?")
    return {"aprobado": respuesta}


def registrar(estado: Estado) -> dict:
    REGISTRO.append(f"{estado['estudiante']}: {estado['nota']}")
    return {"mensaje": f"Nota registrada. Registro: {REGISTRO}"}


def cancelar(estado: Estado) -> dict:
    return {"mensaje": "No se registró nada: la persona dijo que no."}


def rechazar(estado: Estado) -> dict:
    return {"mensaje": f"{estado['nota']} está fuera de la escala 0.0 a 5.0. No se pregunta nada."}


# 3. Las ARISTAS CONDICIONALES
def despues_de_validar(estado: Estado) -> Literal["confirmar", "rechazar"]:
    return "confirmar" if estado["valida"] else "rechazar"


def despues_de_confirmar(estado: Estado) -> Literal["registrar", "cancelar"]:
    return "registrar" if estado["aprobado"] else "cancelar"


# 4. Armar el grafo y compilarlo CON checkpointer (sin él no se puede pausar)
grafo = StateGraph(Estado)
for nombre, funcion in [("validar", validar), ("confirmar", confirmar), ("registrar", registrar),
                        ("cancelar", cancelar), ("rechazar", rechazar)]:
    grafo.add_node(nombre, funcion)
grafo.add_edge(START, "validar")
grafo.add_conditional_edges("validar", despues_de_validar, ["confirmar", "rechazar"])
grafo.add_conditional_edges("confirmar", despues_de_confirmar, ["registrar", "cancelar"])
for nombre in ["registrar", "cancelar", "rechazar"]:
    grafo.add_edge(nombre, END)
app = grafo.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    if "--dibujar" in sys.argv:
        print(app.get_graph().draw_mermaid())
        sys.exit()
    numeros = [a for a in sys.argv[1:] if not a.startswith("--")]
    nota = float(numeros[0]) if numeros else 3.5
    config = {"configurable": {"thread_id": "nota-1"}}  # el nombre de esta conversación

    # 5. Ejecutar: corre hasta terminar... o hasta la pausa.
    print("1) invoke con el estado inicial")
    resultado = app.invoke({"estudiante": "E10001", "nota": nota}, config)

    if "__interrupt__" in resultado:  # el grafo está en pausa
        pregunta = resultado["__interrupt__"][0].value
        print(f"\n⏸  PAUSA · {pregunta}")
        print(f"   El grafo quedó guardado; siguiente nodo: {app.get_state(config).next}")
        if "--aprobar" in sys.argv or "--rechazar" in sys.argv:
            texto = "s" if "--aprobar" in sys.argv else "n"
            print(f"   (s/n): {texto}")
        else:
            texto = input("   (s/n): ")

        # 6. Retomar: el mismo thread_id + Command(resume=respuesta)
        print("\n2) invoke con Command(resume=...) y el mismo thread_id")
        resultado = app.invoke(Command(resume=texto.strip().lower().startswith("s")), config)

    print(f"\n{resultado['mensaje']}")
