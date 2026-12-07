"""Pruebas de aceptación de la historia 0001 · Asignaturas en alerta.

Se escribieron a partir de los criterios de aceptación y de las respuestas de la coordinadora.
Son la definición de "terminado": cuando todas pasan, la historia está lista.
Cópielas a tests/ con:  python sesion-05/preparar_practica.py ../practica-indicadores --pruebas
"""
import pytest

from indicadores import __main__ as cli
from indicadores.calculos import asignaturas_en_alerta
from indicadores.datos import Calificacion


def cal(asignatura, nota, codigo, programa="P1", periodo="2026-1"):
    return Calificacion(periodo, programa, asignatura, codigo, 3, nota)


def curso(asignatura, aprobados, total, programa="P1", periodo="2026-1"):
    """`total` estudiantes en la asignatura, de los cuales `aprobados` aprueban (sin notas de exactamente 3.0)."""
    return [cal(asignatura, 4.0 if i < aprobados else 2.0, f"{asignatura[:3]}{programa}{i}", programa, periodo)
            for i in range(total)]


@pytest.fixture
def datos():
    # Química 50 % · Física 60 % · Cálculo 65 % (justo en el umbral) · Álgebra 90 %
    return (curso("Química", 5, 10) + curso("Física", 6, 10) + curso("Cálculo", 13, 20)
            + curso("Álgebra", 9, 10) + curso("Química", 10, 10, periodo="2025-2"))


# CA1 · las asignaturas con aprobación baja y su tasa
def test_devuelve_las_asignaturas_por_debajo_del_umbral_con_su_tasa(datos):
    assert asignaturas_en_alerta(datos, "2026-1") == [("Química", 0.5), ("Física", 0.6)]


def test_el_umbral_por_defecto_es_065_y_la_tasa_igual_al_umbral_no_esta_en_alerta(datos):
    assert "Cálculo" not in [a for a, _ in asignaturas_en_alerta(datos, "2026-1")]


def test_el_umbral_se_puede_cambiar(datos):
    assert asignaturas_en_alerta(datos, "2026-1", umbral=0.7) == [("Química", 0.5), ("Física", 0.6), ("Cálculo", 0.65)]


def test_ordena_de_la_tasa_mas_baja_a_la_mas_alta_y_los_empates_por_nombre():
    datos = curso("Zoología", 1, 4) + curso("Biología", 1, 4) + curso("Arte", 0, 4)
    assert asignaturas_en_alerta(datos, "2026-1") == [("Arte", 0.0), ("Biología", 0.25), ("Zoología", 0.25)]


def test_solo_mira_el_periodo_pedido(datos):
    # En 2025-2 Química aprobó el 100 %: no está en alerta.
    assert asignaturas_en_alerta(datos, "2025-2") == []


def test_filtra_por_programa():
    datos = curso("Química", 2, 10, programa="P1") + curso("Química", 10, 10, programa="P2")
    assert asignaturas_en_alerta(datos, "2026-1", programa="P2") == []
    assert asignaturas_en_alerta(datos, "2026-1", programa="P1") == [("Química", 0.2)]


# CA2 · ninguna en alerta no es un error; un periodo sin datos sí
def test_ninguna_en_alerta_devuelve_lista_vacia(datos):
    assert asignaturas_en_alerta(datos, "2026-1", umbral=0.1) == []


def test_periodo_sin_datos_es_un_error(datos):
    with pytest.raises(ValueError):
        asignaturas_en_alerta(datos, "2030-1")


def test_programa_sin_datos_en_el_periodo_es_un_error(datos):
    with pytest.raises(ValueError):
        asignaturas_en_alerta(datos, "2026-1", programa="No existe")


# CA3 · desde la terminal
@pytest.fixture
def terminal(datos, monkeypatch):
    monkeypatch.setattr(cli, "cargar_calificaciones", lambda *a, **k: datos)


def test_terminal_muestra_una_linea_por_asignatura(terminal, capsys):
    assert cli.main(["alertas", "2026-1"]) == 0
    assert capsys.readouterr().out.splitlines() == ["Química: 50.00%", "Física: 60.00%"]


def test_terminal_acepta_umbral_y_programa(terminal, capsys):
    assert cli.main(["alertas", "2026-1", "--umbral", "0.7", "--programa", "P1"]) == 0
    assert capsys.readouterr().out.splitlines() == ["Química: 50.00%", "Física: 60.00%", "Cálculo: 65.00%"]


def test_terminal_avisa_cuando_ninguna_esta_en_alerta(terminal, capsys):
    assert cli.main(["alertas", "2026-1", "--umbral", "0.1"]) == 0
    assert capsys.readouterr().out.strip() == "Sin asignaturas en alerta."
