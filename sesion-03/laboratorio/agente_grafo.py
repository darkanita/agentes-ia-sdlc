"""Laboratorio 2 · Su agente como grafo de LangGraph, con instrucciones y límite de pasos.

Complete los TODO. Las pruebas usan un LLM falso: no necesita red ni llave.
    python -m pytest sesion-03/laboratorio/tests -q

El grafo que va a construir:

    START → [modelo] ── no pide herramientas ──────────────→ END
               ▲   ├── pide herramientas y quedan pasos ──→ [herramientas] ─┐
               │   └── pide herramientas y NO quedan pasos → [limite] → END │
               └────────────────────────────────────────────────────────────┘
"""
from __future__ import annotations

from typing import Literal

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode


# TODO 1 · El estado: además de los mensajes (que ya trae MessagesState),
# lleve la cuenta de cuántas veces se ha llamado al modelo.
class Estado(MessagesState):
    pass  # reemplace esta línea


def construir_agente(llm, herramientas: list, instrucciones: str, max_pasos: int = 5):
    """Arma y compila el grafo del agente. Devuelve el grafo compilado."""
    llm_con_herramientas = llm.bind_tools(herramientas)

    # TODO 2 · Nodo "modelo": llama al LLM con las instrucciones (SystemMessage) PRIMERO
    # y luego toda la conversación. Devuelve el mensaje nuevo y suma 1 a "pasos".
    def nodo_modelo(estado: Estado) -> dict:
        raise NotImplementedError("TODO 2")

    # Nodo "limite" (ya está hecho): responde que no alcanzó a terminar.
    def nodo_limite(estado: Estado) -> dict:
        return {"messages": [AIMessage(f"No terminé: llegué al límite de {max_pasos} pasos.")]}

    # TODO 3 · La arista condicional después del modelo:
    #   - si el último mensaje NO pide herramientas       → END
    #   - si pide herramientas pero ya se llegó a max_pasos → "limite"
    #   - si no                                            → "herramientas"
    def decidir(estado: Estado) -> Literal["herramientas", "limite", "__end__"]:
        raise NotImplementedError("TODO 3")

    # TODO 4 · Arme el grafo: los tres nodos (el de herramientas con ToolNode y
    # handle_tool_errors=True), la arista condicional y las aristas fijas. Compílelo.
    raise NotImplementedError("TODO 4")


def preguntar(agente, pregunta: str) -> dict:
    """Ejecuta el agente con una pregunta (ya está hecho)."""
    final = agente.invoke({"messages": [HumanMessage(pregunta)], "pasos": 0})
    return {"respuesta": final["messages"][-1].content, "pasos": final["pasos"], "mensajes": final["messages"]}
