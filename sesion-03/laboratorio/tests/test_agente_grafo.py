from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from conftest import LLMFalso, fallar, pide, sumar
from langchain_core.messages import AIMessage


def agente(mod, guion, max_pasos=5, instrucciones="Eres útil"):
    llm = LLMFalso(guion=list(guion), recibidos=[])
    return llm, mod.construir_agente(llm, [sumar, fallar], instrucciones, max_pasos)


def test_el_grafo_tiene_sus_tres_nodos(mod):
    _, ag = agente(mod, [])
    assert {"modelo", "herramientas", "limite"} <= set(ag.get_graph().nodes)


def test_respuesta_directa(mod):
    _, ag = agente(mod, [AIMessage("Hola")])
    r = mod.preguntar(ag, "saluda")
    assert r["respuesta"] == "Hola" and r["pasos"] == 1


def test_instrucciones_van_primero(mod):
    llm, ag = agente(mod, [AIMessage("ok")], instrucciones="Responde en español")
    mod.preguntar(ag, "¿2+3?")
    primero = llm.recibidos[0]
    assert isinstance(primero[0], SystemMessage) and primero[0].content == "Responde en español"
    assert isinstance(primero[1], HumanMessage) and primero[1].content == "¿2+3?"


def test_las_instrucciones_se_envian_en_cada_paso(mod):
    llm, ag = agente(mod, [pide("sumar", {"a": 2, "b": 3}), AIMessage("Son 5")])
    mod.preguntar(ag, "¿2+3?")
    assert all(isinstance(llamada[0], SystemMessage) for llamada in llm.recibidos)


def test_usa_la_herramienta_y_responde(mod):
    _, ag = agente(mod, [pide("sumar", {"a": 2, "b": 3}), AIMessage("Son 5")])
    r = mod.preguntar(ag, "¿2+3?")
    assert r["respuesta"] == "Son 5" and r["pasos"] == 2
    observaciones = [m for m in r["mensajes"] if isinstance(m, ToolMessage)]
    assert len(observaciones) == 1 and observaciones[0].content == "5.0"


def test_la_observacion_vuelve_al_modelo(mod):
    llm, ag = agente(mod, [pide("sumar", {"a": 2, "b": 3}, "id-7"), AIMessage("Son 5")])
    mod.preguntar(ag, "¿2+3?")
    ultimo = llm.recibidos[1][-1]
    assert isinstance(ultimo, ToolMessage) and ultimo.tool_call_id == "id-7"


def test_un_error_de_herramienta_es_una_observacion(mod):
    _, ag = agente(mod, [pide("fallar", {}), AIMessage("No hay datos para eso")])
    r = mod.preguntar(ag, "x")
    assert r["respuesta"] == "No hay datos para eso"
    error = [m for m in r["mensajes"] if isinstance(m, ToolMessage)][0]
    assert "no hay datos" in error.content


def test_el_limite_detiene_un_agente_en_bucle(mod):
    bucle = [pide("sumar", {"a": 1, "b": 1}, f"c{i}") for i in range(10)]
    llm, ag = agente(mod, bucle, max_pasos=3)
    r = mod.preguntar(ag, "x")
    assert r["respuesta"] == "No terminé: llegué al límite de 3 pasos."
    assert r["pasos"] == 3 and len(llm.recibidos) == 3
    assert len([m for m in r["mensajes"] if isinstance(m, ToolMessage)]) == 2


def test_con_un_paso_de_limite_no_ejecuta_herramientas(mod):
    _, ag = agente(mod, [pide("sumar", {"a": 1, "b": 1})], max_pasos=1)
    r = mod.preguntar(ag, "x")
    assert r["respuesta"] == "No terminé: llegué al límite de 1 pasos." and not [m for m in r["mensajes"] if isinstance(m, ToolMessage)]
