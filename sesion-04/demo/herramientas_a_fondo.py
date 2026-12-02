"""Herramientas a fondo · qué es una herramienta en LangGraph, paso a paso y SIN modelo.

Un agente usa herramientas en cuatro momentos. Este archivo los muestra uno por uno:

  1. DEFINIR    @tool convierte una función en herramienta: nombre + descripción + esquema
  2. DESCRIBIR  eso es exactamente lo que el modelo recibe (el JSON de la sesión 2)
  3. PEDIR      el modelo no ejecuta nada: responde un AIMessage con tool_calls
  4. EJECUTAR   ToolNode ejecuta cada tool_call y devuelve un ToolMessage (la observación)

Uso:
    python sesion-04/demo/herramientas_a_fondo.py                 # los cuatro momentos, sin red
    python sesion-04/demo/herramientas_a_fondo.py --con-modelo    # el paso 3 lo hace un modelo real (necesita .env)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_core.utils.function_calling import convert_to_openai_tool
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode

# Busca la carpeta del curso hacia arriba (así también funciona copiado en mis-pruebas/)
RAIZ = next(c for c in Path(__file__).resolve().parents if (c / "proyectos" / "indicadores").exists())
PROYECTO = RAIZ / "proyectos" / "indicadores"


def crear_herramientas(proyecto: Path = PROYECTO) -> list:
    """Las herramientas del proyecto indicadores (las mismas de la sesión 3)."""
    sys.path.insert(0, str(proyecto / "src"))
    from indicadores import calculos as k
    from indicadores.datos import cargar_calificaciones, cargar_matriculas

    cal = cargar_calificaciones(proyecto / "datos" / "calificaciones.csv")
    mat = cargar_matriculas(proyecto / "datos" / "matriculas.csv")

    # 1 · DEFINIR. @tool lee el NOMBRE de la función, su DOCSTRING y los TIPOS de sus parámetros.
    @tool
    def listar_opciones() -> dict:
        """Programas, asignaturas, periodos y cohortes disponibles en los datos."""
        return {"programas": k.programas(cal), "asignaturas": k.asignaturas(cal),
                "periodos": k.periodos(cal), "cohortes": sorted({m.cohorte for m in mat})}

    @tool
    def tasa_aprobacion(asignatura: str, periodo: str, programa: str | None = None) -> float:
        """Proporción (0 a 1) de estudiantes que aprobaron una asignatura en un periodo.
        Use listar_opciones si no conoce los nombres exactos."""
        return k.tasa_aprobacion(cal, asignatura, periodo, programa)

    @tool
    def tasa_desercion(programa: str, cohorte: str, periodo: str) -> float:
        """Proporción (0 a 1) de una cohorte de un programa que desertó en un periodo."""
        return k.tasa_desercion(mat, programa, cohorte, periodo)

    return [listar_opciones, tasa_aprobacion, tasa_desercion]


def titulo(texto: str) -> None:
    print(f"\n{'─' * 70}\n{texto}\n{'─' * 70}")


def main() -> None:
    herramientas = crear_herramientas()
    tasa_aprobacion = herramientas[1]

    titulo("1 · DEFINIR: @tool convirtió la función en un objeto herramienta")
    print(f"nombre:       {tasa_aprobacion.name}")
    print(f"descripción:  {tasa_aprobacion.description.splitlines()[0]}")
    print(f"argumentos:   {json.dumps(tasa_aprobacion.args, ensure_ascii=False)}")

    titulo("2 · DESCRIBIR: esto es lo que el modelo recibe por cada herramienta")
    print(json.dumps(convert_to_openai_tool(tasa_aprobacion), indent=2, ensure_ascii=False))
    print("\n→ El modelo NO ve el código: solo el nombre, la descripción y el esquema.")
    print("  Si la descripción es mala, el modelo usará mal la herramienta.")

    titulo("3 · PEDIR: el modelo responde un AIMessage con tool_calls (no ejecuta nada)")
    if "--con-modelo" in sys.argv:
        from comun import modelo
        llm = modelo().bind_tools(herramientas)  # bind_tools = "estas son las herramientas que puedes pedir"
        pedido = llm.invoke([HumanMessage("Compara la tasa de aprobación de Cálculo I en 2025-2 y 2026-1")])
        print("(respuesta de un modelo real)")
    else:
        # Lo escribimos a mano: es lo mismo que devolvería el modelo.
        pedido = AIMessage(content="", tool_calls=[
            {"name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I", "periodo": "2025-2"}, "id": "llamada-1"},
            {"name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I", "periodo": "2026-1"}, "id": "llamada-2"},
        ])
        print("(escrito a mano, igual a lo que devolvería un modelo)")
    for t in pedido.tool_calls:
        print(f"  tool_call  id={t['id']}  {t['name']}({t['args']})")
    print("→ Puede pedir VARIAS herramientas a la vez. Cada pedido lleva un id.")

    titulo("4 · EJECUTAR: ToolNode ejecuta cada tool_call y devuelve un ToolMessage")
    # Un grafo de un solo nodo: START → herramientas → END. Recibe el pedido y devuelve las observaciones.
    g = StateGraph(MessagesState)
    g.add_node("herramientas", ToolNode(herramientas, handle_tool_errors=True))
    g.add_edge(START, "herramientas")
    g.add_edge("herramientas", END)
    ejecutar = g.compile()

    def observaciones(mensaje: AIMessage) -> list[ToolMessage]:
        return [m for m in ejecutar.invoke({"messages": [mensaje]})["messages"] if isinstance(m, ToolMessage)]

    for m in observaciones(pedido):
        print(f"  ToolMessage  tool_call_id={m.tool_call_id}  status={m.status}  → {m.content}")
    print("→ El tool_call_id une cada observación con su pedido. Eso es lo que vuelve al modelo.")

    titulo("4b · Cuando algo falla, el error también es una observación")
    errores = AIMessage(content="", tool_calls=[
        {"name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I", "periodo": "2024-1"}, "id": "e-1"},  # no hay datos
        {"name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I"}, "id": "e-2"},                       # falta periodo
        {"name": "borrar_todo", "args": {}, "id": "e-3"},                                                    # no existe
    ])
    for m in observaciones(errores):
        print(f"  {m.tool_call_id}  status={m.status}  → {m.content.splitlines()[0][:110]}")
    print("→ Con handle_tool_errors=True nada se cae: el modelo lee el error y puede corregirse.")


if __name__ == "__main__":
    main()
