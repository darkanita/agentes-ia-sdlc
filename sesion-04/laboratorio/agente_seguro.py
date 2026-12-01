"""Laboratorio 3 · Permisos por rol y aprobación humana.

Complete los TODO. Las pruebas usan un LLM falso y herramientas falsas: no necesita red ni llave.
    python -m pytest sesion-04/laboratorio/tests -q

Dos controles del harness, en dos lugares distintos:

  1. ANTES de construir el agente: ¿qué herramientas puede tener según su rol? (negar por defecto)
  2. DURANTE la ejecución: si va a usar una herramienta que no es de solo lectura, pausar y preguntar.

    START → [modelo] ── no pide herramientas ─────────────→ END
               ▲   ├── solo pide herramientas de lectura ─→ [herramientas] ─┐
               │   └── pide alguna que no es de lectura ─→ [aprobar] ⏸      │
               │                                      sí ──→ [herramientas] │
               │                                      no ──→ [modelo]       │
               └────────────────────────────────────────────────────────────┘
"""
from __future__ import annotations

from typing import Literal

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode
from langgraph.types import Command, interrupt

RECHAZO = "La persona rechazó esta acción. No se ejecutó."


# TODO 1 · Permisos por rol (RBAC). Devuelva solo las herramientas cuyo nombre aparece en
# politica[rol], en el mismo orden en que llegaron. Si el rol no está en la política: lista vacía.
def herramientas_del_rol(herramientas: list, rol: str, politica: dict[str, set[str]]) -> list:
    raise NotImplementedError("TODO 1")


def es_solo_lectura(herramienta) -> bool:
    """(Ya está hecho.) True solo si la herramienta declara readOnlyHint=True en su metadata.
    Si no declara nada, NO se considera de solo lectura: ante la duda, se pide aprobación."""
    return bool((herramienta.metadata or {}).get("readOnlyHint"))


def construir_agente(llm, herramientas: list, instrucciones: str):
    """Arma y compila el grafo del agente, con un checkpointer para poder pausar."""
    sensibles = {h.name for h in herramientas if not es_solo_lectura(h)}
    llm_con_herramientas = llm.bind_tools(herramientas)

    # Nodo "modelo" (ya está hecho): igual al de la sesión 3.
    def nodo_modelo(estado: MessagesState) -> dict:
        respuesta = llm_con_herramientas.invoke([SystemMessage(instrucciones)] + estado["messages"])
        return {"messages": [respuesta]}

    # TODO 2 · La arista condicional después del modelo:
    #   - si el último mensaje no pide herramientas                → END
    #   - si alguna de las herramientas pedidas está en sensibles  → "aprobar"
    #   - si no                                                    → "herramientas"
    def decidir(estado: MessagesState) -> Literal["herramientas", "aprobar", "__end__"]:
        raise NotImplementedError("TODO 2")

    # TODO 3 · El nodo "aprobar":
    #   a) Pause con interrupt(...) entregando {"acciones": [{"herramienta": nombre, "argumentos": args}, ...]}
    #      con TODAS las llamadas del último mensaje. interrupt() devuelve lo que mande la persona (True o False).
    #   b) Si aprobó: Command(goto="herramientas").
    #   c) Si no: Command(goto="modelo", update={"messages": [...]}) con un ToolMessage(RECHAZO, tool_call_id=...)
    #      por cada llamada. Así el modelo se entera y no se ejecuta nada.
    def nodo_aprobar(estado: MessagesState) -> Command[Literal["herramientas", "modelo"]]:
        raise NotImplementedError("TODO 3")

    # TODO 4 · Arme el grafo: nodos "modelo", "aprobar" y "herramientas" (ToolNode con
    # handle_tool_errors=True); START → modelo; la arista condicional; herramientas → modelo.
    # "aprobar" no necesita aristas: su Command dice a dónde sigue. Compile con checkpointer=InMemorySaver().
    raise NotImplementedError("TODO 4")


# ─────────────── Ejecutar, pausar y reanudar (ya está hecho) ───────────────

def _resultado(agente, config) -> dict:
    estado = agente.get_state(config)
    mensajes = estado.values["messages"]
    if estado.interrupts:  # el grafo está en pausa esperando a una persona
        return {"estado": "esperando", "pendiente": estado.interrupts[0].value["acciones"],
                "respuesta": None, "mensajes": mensajes}
    return {"estado": "terminado", "pendiente": None, "respuesta": mensajes[-1].content, "mensajes": mensajes}


def preguntar(agente, pregunta: str, hilo: str = "1") -> dict:
    """Empieza una conversación en el hilo indicado. Puede terminar o quedar esperando aprobación."""
    config = {"configurable": {"thread_id": hilo}, "recursion_limit": 12}
    agente.invoke({"messages": [HumanMessage(pregunta)]}, config)
    return _resultado(agente, config)


def responder(agente, aprobado: bool, hilo: str = "1") -> dict:
    """Reanuda un hilo en pausa con la decisión de la persona."""
    config = {"configurable": {"thread_id": hilo}, "recursion_limit": 12}
    agente.invoke(Command(resume=aprobado), config)
    return _resultado(agente, config)
