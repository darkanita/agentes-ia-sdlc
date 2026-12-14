"""Pruebas del RAG (rag.py) y de su herramienta, con los embeddings "sencillo" (sin red)."""
import pytest

from agente import rag
from agente.herramientas import HERRAMIENTAS_POR_AGENTE, buscar_en_reglamento


def test_trocear_hace_un_fragmento_por_seccion_con_su_fuente():
    fragmentos = rag.trocear()
    assert len(fragmentos) == 10
    assert "reglamento.md#Préstamos" in [f["fuente"] for f in fragmentos]
    assert all("#" in f["fuente"] and f["texto"] for f in fragmentos)


@pytest.mark.parametrize("pregunta, fuente", [
    ("¿Cuántos días puedo tener un libro prestado?", "reglamento.md#Préstamos"),
    ("¿Puedo renovar un libro?", "reglamento.md#Renovaciones"),
    ("¿Cuánto es la multa por retraso?", "reglamento.md#Multas por retraso"),
    ("¿La biblioteca abre los sábados?", "horarios.md#Horario de atención"),
    ("¿Prestan portátiles para llevar a la casa?", "servicios.md#Préstamo de portátiles"),
])
def test_recupera_el_fragmento_que_responde(pregunta, fuente):
    assert rag.buscar(pregunta)[0]["fuente"] == fuente


def test_no_distingue_tildes_ni_mayusculas():
    assert rag.buscar("MULTA POR RETRASO")[0]["fuente"] == rag.buscar("múlta por retráso")[0]["fuente"]


def test_si_no_esta_en_los_documentos_no_devuelve_nada():
    assert rag.buscar("¿Hay parqueadero para bicicletas?") == []


def test_la_herramienta_cita_la_fuente():
    assert buscar_en_reglamento.invoke({"pregunta": "¿Cuánto es la multa por retraso?"}).startswith("[reglamento.md#Multas por retraso]")


def test_la_herramienta_dice_cuando_no_encuentra():
    assert "No encontré" in buscar_en_reglamento.invoke({"pregunta": "¿Hay parqueadero para bicicletas?"})


def test_pregunta_vacia_es_error():
    with pytest.raises(ValueError):
        buscar_en_reglamento.invoke({"pregunta": "  "})


def test_el_agente_de_reglamento_solo_lee():
    assert [h.name for h in HERRAMIENTAS_POR_AGENTE["reglamento"]] == ["buscar_en_reglamento"]
    assert buscar_en_reglamento.metadata["readOnlyHint"] is True
