"""Piezas que comparten las demos de la sesión 3: el modelo, las herramientas y cómo imprimir cada paso.

Las demos importan de aquí para que cada archivo muestre solo lo nuevo. Léalo una vez:
  - modelo()        → el LLM (Groq u OpenRouter, según .env) o un modelo simulado sin red.
  - herramientas()  → las funciones del proyecto indicadores convertidas en herramientas con @tool.
  - mostrar()       → imprime cada paso del agente como RAZONAR / ACTUAR / OBSERVAR.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool

RAIZ = Path(__file__).resolve().parents[2]
PROYECTO = RAIZ / "proyectos" / "indicadores"
PROVEEDORES = {  # los dos exponen una API compatible con la de OpenAI
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "openai/gpt-oss-120b"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "openrouter/free"),
}


# ───────────────────────────── El modelo ─────────────────────────────

def modelo(simulado: bool = False) -> BaseChatModel:
    """Devuelve el LLM que usará el agente. Con simulado=True no necesita red ni llave."""
    if simulado:
        return ModeloSimulado()
    from dotenv import load_dotenv
    from langchain_openai import ChatOpenAI

    load_dotenv(RAIZ / ".env")
    proveedor = os.getenv("PROVEEDOR") or "groq"
    url, var_llave, por_defecto = PROVEEDORES[proveedor]
    if not os.getenv(var_llave):
        sys.exit(f"Falta {var_llave} en .env. Use --simulado o vea preparacion/README.md.")
    # ChatOpenAI habla con cualquier API compatible con la de OpenAI: basta cambiar base_url.
    return ChatOpenAI(base_url=url, api_key=os.environ[var_llave], model=os.getenv("MODELO") or por_defecto, temperature=0)


class ModeloSimulado(BaseChatModel):
    """Un 'LLM' guionado: si la última entrada es la pregunta, pide una herramienta;
    si es el resultado de una herramienta, redacta la respuesta con ese resultado."""

    @property
    def _llm_type(self) -> str:
        return "simulado"

    def bind_tools(self, tools, **kwargs):  # el modelo real necesita conocer las herramientas; este no
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs) -> ChatResult:
        ultimo = messages[-1]
        if isinstance(ultimo, ToolMessage):
            respuesta = AIMessage(content=f"La tasa de aprobación de Cálculo I en 2026-1 fue {float(ultimo.content):.1%}.")
        else:
            respuesta = AIMessage(content="", tool_calls=[{
                "name": "tasa_aprobacion", "args": {"asignatura": "Cálculo I", "periodo": "2026-1"},
                "id": "simulado-1", "type": "tool_call"}])
        return ChatResult(generations=[ChatGeneration(message=respuesta)])


# ─────────────────────────── Las herramientas ───────────────────────────

def herramientas(proyecto: Path = PROYECTO) -> list:
    """Convierte funciones del proyecto indicadores en herramientas para el agente.

    @tool lee el nombre de la función, su docstring y los tipos de sus parámetros, y con eso
    arma la descripción que ve el modelo (el JSON que en la sesión 2 escribíamos a mano).
    """
    sys.path.insert(0, str(proyecto / "src"))
    from indicadores import calculos as k
    from indicadores.datos import cargar_calificaciones, cargar_matriculas

    cal = cargar_calificaciones(proyecto / "datos" / "calificaciones.csv")
    mat = cargar_matriculas(proyecto / "datos" / "matriculas.csv")

    @tool
    def listar_opciones() -> dict:
        """Programas, asignaturas, periodos y cohortes disponibles en los datos."""
        return {"programas": k.programas(cal), "asignaturas": k.asignaturas(cal),
                "periodos": k.periodos(cal), "cohortes": sorted({m.cohorte for m in mat})}

    @tool
    def tasa_aprobacion(asignatura: str, periodo: str, programa: str | None = None) -> float:
        """Proporción (0 a 1) de estudiantes que aprobaron una asignatura en un periodo.
        Opcionalmente, solo los de un programa."""
        return k.tasa_aprobacion(cal, asignatura, periodo, programa)

    @tool
    def tasa_desercion(programa: str, cohorte: str, periodo: str) -> float:
        """Proporción (0 a 1) de una cohorte de un programa que desertó en un periodo."""
        return k.tasa_desercion(mat, programa, cohorte, periodo)

    return [listar_opciones, tasa_aprobacion, tasa_desercion]


# ─────────────────────────── Mostrar cada paso ───────────────────────────

def mostrar(paso: dict) -> None:
    """Imprime lo que produjo cada nodo del grafo en un paso (stream_mode="updates")."""
    for nodo, cambios in paso.items():
        for m in (cambios or {}).get("messages", []):
            if isinstance(m, AIMessage) and m.tool_calls:
                for t in m.tool_calls:
                    print(f"[{nodo}] ACTUAR   {t['name']}({t['args']})")
            elif isinstance(m, AIMessage):
                print(f"[{nodo}] RESPUESTA {m.content}")
            elif isinstance(m, ToolMessage):
                print(f"[{nodo}] OBSERVAR {str(m.content)[:200]}")
