"""Carga laboratorio/agente_grafo.py, o la solución de la docente si AGENTE_SOLUCION=1 (solo en su repositorio)."""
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
ARCHIVO = SESION / ("solucion" if os.getenv("AGENTE_SOLUCION") == "1" else "laboratorio") / "agente_grafo.py"
spec = importlib.util.spec_from_file_location("agente_grafo_lab", ARCHIVO)
modulo = importlib.util.module_from_spec(spec)
sys.modules["agente_grafo_lab"] = modulo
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


def pide(nombre, args, id_="c1"):
    return AIMessage(content="", tool_calls=[{"name": nombre, "args": args, "id": id_, "type": "tool_call"}])


@tool
def sumar(a: float, b: float) -> float:
    """Suma dos números."""
    return a + b


@tool
def fallar() -> str:
    """Siempre falla."""
    raise ValueError("no hay datos")


@pytest.fixture
def mod():
    return modulo
