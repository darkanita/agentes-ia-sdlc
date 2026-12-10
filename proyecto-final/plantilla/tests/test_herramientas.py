"""Pruebas de las herramientas: una por comportamiento, incluidos los errores. Reemplácelas por las de su caso."""
import pytest

from agente.agente import es_solo_lectura
from agente.herramientas import buscar_libros, reservar_libro


def test_buscar_por_autor():
    codigos = [l["codigo"] for l in buscar_libros.invoke({"texto": "garcía márquez"})]
    assert codigos == ["L001", "L004"]


def test_buscar_sin_resultados_es_un_error_legible():
    with pytest.raises(ValueError, match="No hay libros"):
        buscar_libros.invoke({"texto": "Harry"})


def test_reservar_escribe_la_reserva(salidas_temporales):
    assert reservar_libro.invoke({"codigo": "L001", "usuario": "U001"}) == "Reservado 'Cien años de soledad' para U001."
    assert (salidas_temporales / "reservas.jsonl").read_text(encoding="utf-8").count("L001") == 1


@pytest.mark.parametrize("codigo, usuario, error", [("L999", "U001", "No existe el libro"),
                                                    ("L001", "U999", "No existe el usuario"),
                                                    ("L002", "U001", "no tiene ejemplares")])
def test_reservar_rechaza_lo_invalido(codigo, usuario, error):
    with pytest.raises(ValueError, match=error):
        reservar_libro.invoke({"codigo": codigo, "usuario": usuario})


def test_cada_herramienta_declara_si_es_de_lectura():
    assert es_solo_lectura(buscar_libros) and not es_solo_lectura(reservar_libro)
