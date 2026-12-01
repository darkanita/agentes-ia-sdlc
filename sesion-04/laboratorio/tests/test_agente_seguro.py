from langchain_core.messages import AIMessage, ToolMessage

from conftest import EFECTOS, LLMFalso, borrar, consultar, guardar, pide

POLITICA = {"analista": {"consultar", "guardar"}, "coordinador": {"consultar", "guardar", "borrar"}}
TODAS = [consultar, guardar, borrar]


def agente(mod, guion):
    llm = LLMFalso(guion=list(guion), recibidos=[])
    return llm, mod.construir_agente(llm, TODAS, "Eres útil")


# ─────────────── TODO 1 · permisos por rol ───────────────

def test_cada_rol_ve_solo_sus_herramientas(mod):
    assert [h.name for h in mod.herramientas_del_rol(TODAS, "analista", POLITICA)] == ["consultar", "guardar"]
    assert [h.name for h in mod.herramientas_del_rol(TODAS, "coordinador", POLITICA)] == ["consultar", "guardar", "borrar"]


def test_un_rol_desconocido_no_ve_nada(mod):
    assert mod.herramientas_del_rol(TODAS, "invitado", POLITICA) == []


def test_conserva_el_orden_en_que_llegaron(mod):
    al_reves = [borrar, guardar, consultar]
    assert [h.name for h in mod.herramientas_del_rol(al_reves, "coordinador", POLITICA)] == ["borrar", "guardar", "consultar"]


# ─────────────── TODO 2 a 4 · aprobación humana ───────────────

def test_el_grafo_tiene_sus_tres_nodos(mod):
    _, ag = agente(mod, [])
    assert {"modelo", "aprobar", "herramientas"} <= set(ag.get_graph().nodes)


def test_responde_sin_herramientas(mod):
    _, ag = agente(mod, [AIMessage("Hola")])
    r = mod.preguntar(ag, "saluda")
    assert r["estado"] == "terminado" and r["respuesta"] == "Hola"


def test_lectura_no_pide_aprobacion(mod):
    _, ag = agente(mod, [pide(("consultar", {"tema": "notas"})), AIMessage("Listo")])
    r = mod.preguntar(ag, "consulta")
    assert r["estado"] == "terminado" and r["respuesta"] == "Listo"
    assert [m.content for m in r["mensajes"] if isinstance(m, ToolMessage)] == ["dato sobre notas"]


def test_escritura_pausa_antes_de_ejecutar(mod):
    _, ag = agente(mod, [pide(("guardar", {"texto": "reporte"})), AIMessage("Guardado")])
    r = mod.preguntar(ag, "guarda")
    assert r["estado"] == "esperando"
    assert r["pendiente"] == [{"herramienta": "guardar", "argumentos": {"texto": "reporte"}}]
    assert EFECTOS == []  # todavía no se ejecutó nada


def test_aprobar_ejecuta_y_continua(mod):
    _, ag = agente(mod, [pide(("guardar", {"texto": "reporte"})), AIMessage("Guardado")])
    mod.preguntar(ag, "guarda")
    r = mod.responder(ag, True)
    assert r["estado"] == "terminado" and r["respuesta"] == "Guardado"
    assert EFECTOS == ["reporte"]


def test_rechazar_no_ejecuta_y_el_modelo_se_entera(mod):
    llm, ag = agente(mod, [pide(("guardar", {"texto": "reporte"})), AIMessage("No lo guardé")])
    mod.preguntar(ag, "guarda")
    r = mod.responder(ag, False)
    assert r["estado"] == "terminado" and r["respuesta"] == "No lo guardé"
    assert EFECTOS == []
    observacion = llm.recibidos[-1][-1]  # lo último que vio el modelo antes de responder
    assert isinstance(observacion, ToolMessage) and observacion.tool_call_id == "c0"
    assert observacion.content == mod.RECHAZO


def test_sin_anotacion_se_pide_aprobacion(mod):
    _, ag = agente(mod, [pide(("borrar", {"nombre": "x"})), AIMessage("ok")])
    r = mod.preguntar(ag, "borra")
    assert r["estado"] == "esperando" and EFECTOS == []


def test_si_mezcla_lectura_y_escritura_pide_aprobacion_para_todo(mod):
    _, ag = agente(mod, [pide(("consultar", {"tema": "a"}), ("guardar", {"texto": "b"})), AIMessage("ok")])
    r = mod.preguntar(ag, "consulta y guarda")
    assert r["estado"] == "esperando" and len(r["pendiente"]) == 2
    r = mod.responder(ag, False)
    rechazos = [m for m in r["mensajes"] if isinstance(m, ToolMessage)]
    assert len(rechazos) == 2 and all(m.content == mod.RECHAZO for m in rechazos)


def test_cada_hilo_tiene_su_propia_pausa(mod):
    _, ag = agente(mod, [pide(("guardar", {"texto": "uno"})), pide(("guardar", {"texto": "dos"})),
                         AIMessage("hilo B listo"), AIMessage("hilo A listo")])
    assert mod.preguntar(ag, "guarda uno", hilo="A")["estado"] == "esperando"
    assert mod.preguntar(ag, "guarda dos", hilo="B")["estado"] == "esperando"
    assert mod.responder(ag, True, hilo="B")["respuesta"] == "hilo B listo"
    assert EFECTOS == ["dos"]  # el hilo A sigue en pausa
    assert mod.responder(ag, True, hilo="A")["respuesta"] == "hilo A listo"
    assert EFECTOS == ["dos", "uno"]
