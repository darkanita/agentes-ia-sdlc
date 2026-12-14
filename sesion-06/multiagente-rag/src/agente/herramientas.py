"""LAS HERRAMIENTAS de la biblioteca ficticia, ahora con RAG.

  - buscar_libros           → LECTURA   (datos/biblioteca.json)
  - buscar_en_reglamento    → LECTURA   (RAG: documentos/*.md, ver rag.py)   ← NUEVA
  - reservar_libro          → ESCRITURA (pide aprobación humana antes)

Reglas para sus herramientas (sesiones 2 a 4):
  1. Una herramienta hace UNA cosa. El nombre dice qué hace; el docstring dice CUÁNDO usarla.
  2. Si algo sale mal, lance ValueError con un mensaje que el modelo pueda leer y corregir.
  3. Marque cada una con @lectura o @escritura: de eso depende si se pide aprobación.
  4. Solo datos de prueba.
"""
from __future__ import annotations

import json
from pathlib import Path

from langchain_core.tools import tool

from . import rag

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "datos" / "biblioteca.json"
SALIDAS = RAIZ / "salidas"  # lo que escriben las herramientas de escritura (está en .gitignore)


def lectura(funcion):
    """Convierte la función en herramienta de SOLO LECTURA (no pide aprobación)."""
    h = tool(funcion)
    h.metadata = {"readOnlyHint": True}
    return h


def escritura(funcion):
    """Convierte la función en herramienta de ESCRITURA (pide aprobación humana)."""
    h = tool(funcion)
    h.metadata = {"readOnlyHint": False}
    return h


def _cargar() -> dict:
    return json.loads(DATOS.read_text(encoding="utf-8"))


# ───────────────────────────── Herramientas de lectura ─────────────────────────────

@lectura
def buscar_libros(texto: str) -> list[dict]:
    """Busca libros cuyo título o autor contenga el texto (sin distinguir mayúsculas).
    Devuelve código, título, autor y ejemplares disponibles."""
    t = texto.lower().strip()
    if not t:
        raise ValueError("Escriba un texto para buscar (título o autor).")
    encontrados = [l for l in _cargar()["libros"] if t in l["titulo"].lower() or t in l["autor"].lower()]
    if not encontrados:
        raise ValueError(f"No hay libros con '{texto}' en el título o el autor.")
    return encontrados


@lectura
def buscar_en_reglamento(pregunta: str) -> str:
    """Busca en los documentos de la biblioteca (reglamento, horarios, servicios) los fragmentos que
    responden una pregunta sobre préstamos, renovaciones, reservas, multas, horarios o servicios.
    Devuelve cada fragmento con su fuente entre corchetes."""
    if not pregunta.strip():
        raise ValueError("Escriba la pregunta que quiere buscar en el reglamento.")
    fragmentos = rag.buscar(pregunta)
    if not fragmentos:
        return "No encontré nada sobre eso en los documentos de la biblioteca."
    return "\n".join(f"[{f['fuente']}] {f['texto']}" for f in fragmentos)


# ──────────────────────────── Herramientas de escritura ────────────────────────────

@escritura
def reservar_libro(codigo: str, usuario: str) -> str:
    """Reserva un ejemplar de un libro (por su código, por ejemplo L001) para un usuario (por ejemplo U001).
    Úsela solo cuando le pidan reservar y ya sepa el código del libro."""
    datos = _cargar()
    libro = next((l for l in datos["libros"] if l["codigo"] == codigo), None)
    if libro is None:
        raise ValueError(f"No existe el libro {codigo}. Use buscar_libros para encontrar el código.")
    if usuario not in datos["usuarios"]:
        raise ValueError(f"No existe el usuario {usuario}.")
    if libro["disponibles"] < 1:
        raise ValueError(f"'{libro['titulo']}' no tiene ejemplares disponibles.")
    SALIDAS.mkdir(exist_ok=True)
    archivo = SALIDAS / "reservas.jsonl"
    with archivo.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"codigo": codigo, "usuario": usuario}, ensure_ascii=False) + "\n")
    return f"Reservado '{libro['titulo']}' para {usuario}."


# Qué herramientas tiene cada agente del equipo (equipo.py). Cámbielo para su caso.
HERRAMIENTAS_POR_AGENTE = {
    "consultas": [buscar_libros],
    "acciones": [buscar_libros, reservar_libro],
    "reglamento": [buscar_en_reglamento],
}
