"""Pruebas del equipo con un LLM falso: el supervisor, la aprobación humana y los frenos."""
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.types import Command

from agente import equipo as eq
from conftest import LLMFalso, pide

CONFIG = {"configurable": {"thread_id": "prueba"}, "recursion_limit": 40}


def armar(supervisor, guiones):
    """guiones: {nombre_agente: [mensajes que responde ese agente, en orden]}"""
    modelos = {"supervisor": LLMFalso(decisiones=list(supervisor))}
    modelos.update({n: LLMFalso(guion=list(g)) for n, g in guiones.items()})
    return eq.construir_equipo(lambda rol: modelos.get(rol, LLMFalso()))


def correr(equipo, texto="petición"):
    return equipo.invoke({"messages": [HumanMessage(texto)], "decisiones": 0}, CONFIG)


def test_el_grafo_tiene_supervisor_y_agentes():
    nodos = set(armar([], {}).get_graph().nodes)
    assert {"supervisor", *eq.AGENTES} <= nodos


def test_el_supervisor_delega_y_termina():
    r = correr(armar(["consultas", "FIN"], {"consultas": [pide("buscar_libros", {"texto": "María"}), AIMessage("L003")]}))
    assert [m.content for m in r["messages"][1:]] == ["[consultas] L003"]


def test_la_escritura_pausa_antes_de_ejecutar(salidas_temporales):
    r = correr(armar(["acciones", "FIN"], {"acciones": [pide("reservar_libro", {"codigo": "L001", "usuario": "U001"}), AIMessage("ok")]}))
    assert r["__interrupt__"][0].value["acciones"][0]["herramienta"] == "reservar_libro"
    assert not (salidas_temporales / "reservas.jsonl").exists()


def test_aprobar_ejecuta(salidas_temporales):
    e = armar(["acciones", "FIN"], {"acciones": [pide("reservar_libro", {"codigo": "L001", "usuario": "U001"}), AIMessage("Reservado")]})
    correr(e)
    r = e.invoke(Command(resume=True), CONFIG)
    assert r["messages"][-1].content == "[acciones] Reservado"
    assert (salidas_temporales / "reservas.jsonl").exists()


def test_rechazar_no_ejecuta(salidas_temporales):
    e = armar(["acciones", "FIN"], {"acciones": [pide("reservar_libro", {"codigo": "L001", "usuario": "U001"}), AIMessage("No reservé")]})
    correr(e)
    r = e.invoke(Command(resume=False), CONFIG)
    assert r["messages"][-1].content == "[acciones] No reservé"
    assert not (salidas_temporales / "reservas.jsonl").exists()


def test_una_opcion_no_permitida_termina():
    r = correr(armar(["inventado"], {}))
    assert "Opción no permitida" in r["messages"][-1].content


def test_el_limite_de_decisiones_detiene_al_supervisor():
    vueltas = ["consultas"] * eq.LIMITE_DECISIONES
    r = correr(armar(vueltas, {"consultas": [AIMessage(f"vuelta {i}") for i in range(eq.LIMITE_DECISIONES)]}))
    assert "límite de decisiones" in r["messages"][-1].content
