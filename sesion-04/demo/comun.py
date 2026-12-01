"""Piezas que comparten las demos de la sesión 4. Léalo una vez:

  - modelo()              → el LLM (Groq u OpenRouter, según .env) o un modelo simulado sin red.
  - herramientas_mcp()    → arranca el servidor MCP y entrega sus herramientas como herramientas de LangChain.
  - solo_lectura()        → ¿el servidor declaró la herramienta como de solo lectura?
  - mostrar()             → imprime cada paso del agente como ACTUAR / OBSERVAR / RESPUESTA.
"""
from __future__ import annotations

import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
PROYECTO = RAIZ / "proyectos" / "indicadores"
SERVIDOR = AQUI / "servidor_mcp.py"
INSTRUCCIONES = AQUI / "instrucciones.md"
PROVEEDORES = {  # los dos exponen una API compatible con la de OpenAI
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "openai/gpt-oss-120b"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "openrouter/free"),
}


# ───────────────────────────── El modelo ─────────────────────────────

def modelo(simulado: bool = False) -> BaseChatModel:
    """El mismo de la sesión 3. Con simulado=True no necesita red ni llave."""
    if simulado:
        return ModeloSimulado()
    from dotenv import load_dotenv
    from langchain_openai import ChatOpenAI

    load_dotenv(RAIZ / ".env")
    proveedor = os.getenv("PROVEEDOR") or "groq"
    url, var_llave, por_defecto = PROVEEDORES[proveedor]
    if not os.getenv(var_llave):
        sys.exit(f"Falta {var_llave} en .env. Use --simulado o vea preparacion/README.md.")
    return ChatOpenAI(base_url=url, api_key=os.environ[var_llave], model=os.getenv("MODELO") or por_defecto, temperature=0)


class ModeloSimulado(BaseChatModel):
    """Un 'LLM' guionado para ensayar sin red. Sabe tres cosas:
    - "promedio ..."           → usa promedio_estudiante si su rol la tiene; si no, dice que no puede.
    - "... guarda un reporte"  → consulta la tasa y después llama a guardar_reporte.
    - cualquier otra pregunta  → consulta la tasa de aprobación de Cálculo I en 2026-1.
    """
    disponibles: list[str] = []

    @property
    def _llm_type(self) -> str:
        return "simulado"

    def bind_tools(self, tools, **kwargs):  # recuerda qué herramientas le dieron (depende del rol)
        return ModeloSimulado(disponibles=[t.name for t in tools])

    def _generate(self, messages, stop=None, run_manager=None, **kwargs) -> ChatResult:
        pregunta = next(m.content for m in reversed(messages) if isinstance(m, HumanMessage)).lower()
        observaciones = [m for m in messages if isinstance(m, ToolMessage)]
        ultimo = messages[-1]

        def pedir(nombre: str, args: dict) -> AIMessage:
            return AIMessage(content="", tool_calls=[{"name": nombre, "args": args,
                                                      "id": f"sim-{len(observaciones)}", "type": "tool_call"}])

        if "promedio" in pregunta:
            if "promedio_estudiante" not in self.disponibles:
                respuesta = AIMessage("No tengo una herramienta para consultar estudiantes individuales con este rol.")
            elif not observaciones:
                respuesta = pedir("promedio_estudiante", {"codigo_estudiante": "E10001"})
            else:
                respuesta = AIMessage(f"El promedio ponderado de E10001 es {texto(ultimo.content)}. (promedio_estudiante)")
        elif not observaciones:
            respuesta = pedir("tasa_aprobacion", {"asignatura": "Cálculo I", "periodo": "2026-1"})
        elif "guarda" in pregunta and len(observaciones) == 1:
            tasa = float(texto(observaciones[0].content))
            respuesta = pedir("guardar_reporte", {
                "nombre": "aprobacion-calculo-i-2026-1",
                "contenido": f"# Aprobación de Cálculo I, 2026-1\n\nTasa de aprobación: {tasa:.1%}.\n"})
        elif "rechaz" in texto(ultimo.content).lower():
            respuesta = AIMessage("No guardé el reporte: la persona rechazó la acción.")
        elif "guarda" in pregunta:
            respuesta = AIMessage(f"Listo. {texto(ultimo.content)}. (guardar_reporte)")
        else:
            respuesta = AIMessage(f"La tasa de aprobación de Cálculo I en 2026-1 fue {float(texto(ultimo.content)):.1%}. "
                                  "(tasa_aprobacion)")
        return ChatResult(generations=[ChatGeneration(message=respuesta)])


# ─────────────────────── Las herramientas, desde MCP ───────────────────────

@asynccontextmanager
async def herramientas_mcp(rol: str = "analista", proyecto: Path = PROYECTO):
    """Arranca el servidor MCP como un proceso aparte y entrega sus herramientas.

    Mientras dure el `async with`, el servidor sigue vivo y cada herramienta le habla por stdio.
    No escribimos ninguna herramienta aquí: llegan del servidor, con su nombre, descripción y
    parámetros (es lo que en la sesión 3 hacía @tool).
    """
    from langchain_mcp_adapters.client import MultiServerMCPClient
    from langchain_mcp_adapters.tools import load_mcp_tools

    cliente = MultiServerMCPClient({"indicadores": {
        "transport": "stdio",
        "command": sys.executable,                       # el mismo Python del entorno virtual
        "args": [str(SERVIDOR), "--proyecto", str(proyecto)],
        "env": {"ROL": rol},                              # el rol viaja como variable de entorno
    }})
    async with cliente.session("indicadores") as sesion:
        yield await load_mcp_tools(sesion)


def solo_lectura(herramienta) -> bool:
    """True si el servidor anotó la herramienta con readOnlyHint=True."""
    return bool((herramienta.metadata or {}).get("readOnlyHint"))


# ─────────────────────────── Mostrar cada paso ───────────────────────────

def texto(contenido) -> str:
    """El contenido de un mensaje como texto (MCP puede devolver una lista de bloques)."""
    if isinstance(contenido, list):
        return " ".join(b.get("text", "") if isinstance(b, dict) else str(b) for b in contenido)
    return str(contenido)


def mostrar(paso: dict) -> None:
    """Imprime lo que produjo cada nodo del grafo en un paso (stream_mode="updates")."""
    for nodo, cambios in paso.items():
        if nodo == "__interrupt__":
            continue  # la pausa la muestra cada demo a su manera
        for m in (cambios or {}).get("messages", []):
            if isinstance(m, AIMessage) and m.tool_calls:
                for t in m.tool_calls:
                    print(f"[{nodo}] ACTUAR   {t['name']}({t['args']})")
            elif isinstance(m, AIMessage):
                print(f"[{nodo}] RESPUESTA {texto(m.content)}")
            elif isinstance(m, ToolMessage):
                print(f"[{nodo}] OBSERVAR {texto(m.content)[:200]}")
