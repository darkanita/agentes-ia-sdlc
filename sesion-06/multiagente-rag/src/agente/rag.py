"""RAG con una base de datos vectorial (ChromaDB): RECUPERAR fragmentos para que el modelo responda con ellos.

    documentos/*.md ─trocear─► fragmentos ─embeddings─► vectores en Chroma ─query(pregunta)─► los k más cercanos

    1. Trocear:    cada sección "## Título" de un .md es un fragmento, con su fuente "archivo.md#Título".
    2. Indexar:    Chroma convierte cada fragmento en un vector (embedding) y lo guarda con su fuente.
    3. Recuperar:  la pregunta también se convierte en vector; Chroma devuelve los fragmentos más cercanos
                   (distancia coseno: 0 = mismo sentido). Los que quedan lejos se descartan (DISTANCIA_MAXIMA).
    4. Generar:    el agente recibe los fragmentos (la herramienta) y responde CITANDO la fuente.

Embeddings (variable RAG_EMBEDDINGS):
  - "local" (por defecto): el modelo all-MiniLM-L6-v2 de Chroma, que corre en su computador.
    Se descarga solo la primera vez (unos 80 MB). Sin llave y sin pagar.
  - "multilingue": paraphrase-multilingual-MiniLM-L12-v2 (open source, entiende español), con
    sentence-transformers. Es el modelo de la sesión 7. Se descarga la primera vez (unos 470 MB).
  - "sencillo": un vector de palabras hecho aquí mismo, sin descargas. Lo usan las pruebas.
    No entiende sinónimos: es solo para probar sin red.

    python -m agente.rag "¿Cuántos días dura el préstamo?"     → muestra los fragmentos y sus distancias
"""
from __future__ import annotations

import hashlib
import math
import os
import re
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

import chromadb
from chromadb.api.types import Documents, EmbeddingFunction, Embeddings
from chromadb.config import Settings
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")  # por si RAG_EMBEDDINGS está en .env
DOCUMENTOS = Path(__file__).resolve().parents[2] / "documentos"
MODELO_MULTILINGUE = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
DISTANCIA_MAXIMA = {"local": 0.75, "multilingue": 0.6, "sencillo": 0.85}  # más lejos que esto: "no está en los documentos"
VACIAS = set("a al como con cual cuales cuando de del dime el en es hay la las lo los mas me mi no o para pero por puedo que se si sin su sus un una y ya".split())


def trocear(carpeta: Path = DOCUMENTOS) -> list[dict]:
    """Un fragmento por cada sección '## ...' de cada .md."""
    fragmentos = []
    for archivo in sorted(carpeta.glob("*.md")):
        for seccion in archivo.read_text(encoding="utf-8").split("\n## ")[1:]:
            titulo, _, cuerpo = seccion.partition("\n")
            fragmentos.append({"fuente": f"{archivo.name}#{titulo.strip()}", "texto": f"{titulo.strip()}. {' '.join(cuerpo.split())}"})
    return fragmentos


class EmbeddingSencillo(EmbeddingFunction[Documents]):
    """Vector de 256 posiciones: cada palabra (sin tildes, recortada a 5 letras) suma 1 en una posición.
    Solo para pruebas sin red: dos textos se parecen si comparten palabras, no si significan lo mismo."""

    def __init__(self) -> None:
        pass

    @staticmethod
    def name() -> str:
        return "sencillo"

    def get_config(self) -> dict:
        return {}

    @staticmethod
    def build_from_config(config: dict) -> "EmbeddingSencillo":
        return EmbeddingSencillo()

    def __call__(self, textos: Documents) -> Embeddings:
        vectores = []
        for texto in textos:
            v = [0.0] * 256
            texto = "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))
            for p in re.findall(r"[a-z0-9]+", texto):
                if p not in VACIAS:
                    v[int(hashlib.md5(p[:5].encode()).hexdigest(), 16) % 256] += 1.0
            norma = math.sqrt(sum(x * x for x in v)) or 1.0
            vectores.append([x / norma for x in v])
        return vectores


def tipo_de_embeddings() -> str:
    return os.getenv("RAG_EMBEDDINGS", "local")


def _embeddings():
    if tipo_de_embeddings() == "sencillo":
        return EmbeddingSencillo()
    if tipo_de_embeddings() == "multilingue":   # pip install sentence-transformers
        from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction
        return SentenceTransformerEmbeddingFunction(model_name=MODELO_MULTILINGUE, normalize_embeddings=True)
    from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
    return DefaultEmbeddingFunction()   # all-MiniLM-L6-v2 en ONNX, local


@lru_cache(maxsize=None)
def coleccion(tipo: str, carpeta: Path = DOCUMENTOS):
    """Crea la colección en memoria e indexa los fragmentos (una vez por ejecución)."""
    cliente = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
    col = cliente.get_or_create_collection(f"biblioteca-{tipo}", embedding_function=_embeddings(),
                                           metadata={"hnsw:space": "cosine"})
    fragmentos = trocear(carpeta)
    col.upsert(ids=[f["fuente"] for f in fragmentos], documents=[f["texto"] for f in fragmentos],
               metadatas=[{"fuente": f["fuente"]} for f in fragmentos])
    return col


def buscar(pregunta: str, k: int = 2, carpeta: Path = DOCUMENTOS) -> list[dict]:
    """Los k fragmentos más cercanos a la pregunta que no pasan de DISTANCIA_MAXIMA."""
    tipo = tipo_de_embeddings()
    r = coleccion(tipo, carpeta).query(query_texts=[pregunta], n_results=k, include=["documents", "metadatas", "distances"])
    encontrados = [{"fuente": m["fuente"], "texto": d, "distancia": round(dist, 2)}
                   for d, m, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])]
    return [f for f in encontrados if f["distancia"] <= DISTANCIA_MAXIMA[tipo]]


if __name__ == "__main__":  # para calibrar: python -m agente.rag "su pregunta"
    pregunta = " ".join(sys.argv[1:]) or "¿Cuántos días dura el préstamo?"
    print(f"Embeddings: {tipo_de_embeddings()} · distancia máxima: {DISTANCIA_MAXIMA[tipo_de_embeddings()]}")
    r = coleccion(tipo_de_embeddings()).query(query_texts=[pregunta], n_results=4, include=["metadatas", "distances"])
    for m, d in zip(r["metadatas"][0], r["distances"][0]):
        print(f"  {d:.2f}  {m['fuente']}")
