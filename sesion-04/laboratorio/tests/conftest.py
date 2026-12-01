"""Carga laboratorio/agente_seguro.py, o la solución de la docente si AGENTE_SOLUCION=1 (solo en su repositorio)."""
import importlib.util
import os
import sys
from pathlib import Path

import pytest
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool

SESION = Path(__file__).resolve().parents[2]
ARCHIVO = SESION / ("solucion" if os.getenv("AGENTE_SOLUCION") == "1" else "laboratorio") / "agente_seguro.py"
spec = importlib.util.spec_from_file_location("agente_seguro_lab", ARCHIVO)
modulo = importlib.util.module_from_spec(spec)
sys.modules["agente_seguro_lab"] = modulo
spec.loader.exec_module(modulo)


class LLMFalso(BaseChatModel):
    """Responde con un guion y guarda los mensajes que recibió en cada llamada."""
    guion: list = []
    recibidos: list = []

    @property
    def _llm_type(self) -> str:
        return "falso"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        self.recibidos.append(list(messages))
        mensaje = self.guion.pop(0) if self.guion else AIMessage("fin del guion")
        return ChatResult(generations=[ChatGeneration(message=mensaje)])


def pide(*llamadas):
    """pide(("consultar", {"tema": "x"}), ...) → un AIMessage que pide esas herramientas."""
    return AIMessage(content="", tool_calls=[{"name": n, "args": a, "id": f"c{i}", "type": "tool_call"}
                                             for i, (n, a) in enumerate(llamadas)])


EFECTOS: list = []  # lo que las herramientas de escritura hicieron "en el mundo"


@tool
def consultar(tema: str) -> str:
    """Consulta un dato (solo lectura)."""
    return f"dato sobre {tema}"


@tool
def guardar(texto: str) -> str:
    """Guarda un texto (escritura)."""
    EFECTOS.append(texto)
    return "guardado"


@tool
def borrar(nombre: str) -> str:
    """Borra algo. No declara si es de solo lectura."""
    EFECTOS.append(f"borrado {nombre}")
    return "borrado"


consultar.metadata = {"readOnlyHint": True}
guardar.metadata = {"readOnlyHint": False}
# borrar no tiene metadata: el agente no sabe qué hace


@pytest.fixture
def mod():
    return modulo


@pytest.fixture(autouse=True)
def limpiar_efectos():
    EFECTOS.clear()
    yield
    EFECTOS.clear()
