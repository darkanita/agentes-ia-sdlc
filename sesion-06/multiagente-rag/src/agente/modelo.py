"""EL MODELO: uno real (Groq u OpenRouter, gratis, según .env) o uno simulado para demostrar sin llave.

Para su caso, adapte GUION_SIMULADO: qué herramienta usa el agente simulado según las palabras de la petición.
"""
from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.runnables import RunnableLambda

RAIZ = Path(__file__).resolve().parents[2]
PROVEEDORES = {
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "openai/gpt-oss-120b"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", "openrouter/free"),
}

# (palabra en la petición, sin tildes, herramienta, argumentos). El agente simulado usa la primera que aplique
# y que esté entre SUS herramientas. Cámbielo para su caso.
GUION_SIMULADO = [
    ("reserv", "reservar_libro", {"codigo": "L001", "usuario": "U001"}),
    ("soledad", "buscar_libros", {"texto": "soledad"}),
    ("", "buscar_libros", {"texto": "García Márquez"}),
    ("", "buscar_en_reglamento", {"pregunta": "{peticion}"}),   # {peticion} = el texto que escribió la persona
]
PALABRAS_DE_ACCION = ["reserv"]  # si aparecen, el supervisor simulado también llama al agente "acciones"
PALABRAS_DE_REGLAMENTO = ["cuant", "multa", "horario", "renov", "abre", "regla", "portatil", "sala", "domingo", "parqueadero"]
PALABRAS_DE_CATALOGO = ["busca", "reserv", "soledad", "marquez", "libros de"]


def _normal(texto: str) -> str:
    """Minúsculas y sin tildes, para comparar palabras ("Resérvalo" → "reservalo")."""
    return "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))


def modelo_real():
    from dotenv import load_dotenv
    from langchain_openai import ChatOpenAI

    load_dotenv(RAIZ / ".env")
    proveedor = os.getenv("PROVEEDOR") or "groq"
    url, var, por_defecto = PROVEEDORES[proveedor]
    if not os.getenv(var):
        sys.exit(f"Falta {var} en .env. Use --simulado para probar sin llave.")
    return ChatOpenAI(base_url=url, api_key=os.environ[var], model=os.getenv("MODELO") or por_defecto, temperature=0)


class Simulado(BaseChatModel):
    """Un modelo guionado. rol = "supervisor" o el nombre de un agente."""
    rol: str
    disponibles: list[str] = []

    @property
    def _llm_type(self) -> str:
        return "simulado"

    def bind_tools(self, tools, **kwargs):
        return Simulado(rol=self.rol, disponibles=[t.name for t in tools])

    def with_structured_output(self, schema, **kwargs):
        def decidir(mensajes):  # el supervisor simulado: (reglamento) → (consultas) → (acciones) → FIN
            texto = mensajes[-1].content
            peticion = _normal(texto.split("\n")[0])
            de_reglamento = any(p in peticion for p in PALABRAS_DE_REGLAMENTO)
            de_catalogo = any(p in peticion for p in PALABRAS_DE_CATALOGO) or not de_reglamento
            if de_reglamento and "[reglamento]" not in texto:
                return schema(siguiente="reglamento", motivo="preguntan por las reglas: buscar en los documentos")
            if de_catalogo and "[consultas]" not in texto:
                return schema(siguiente="consultas", motivo="primero, buscar la información")
            if any(p in peticion for p in PALABRAS_DE_ACCION) and "[acciones]" not in texto:
                return schema(siguiente="acciones", motivo="piden una acción")
            return schema(siguiente="FIN", motivo="ya está todo")
        return RunnableLambda(decidir)

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        original = next(m.content for m in messages if m.type == "human").split("\n")[0].removeprefix("Petición: ")
        peticion = _normal(original)
        observaciones = [m for m in messages if isinstance(m, ToolMessage)]
        if observaciones:
            r = AIMessage(f"Resultado: {observaciones[-1].content}")
        else:
            paso = next(((h, a) for p, h, a in GUION_SIMULADO if p in peticion and h in self.disponibles), None)
            if paso is None:
                r = AIMessage("No tengo una herramienta para eso.")
            else:
                args = {k: v.replace("{peticion}", original) if isinstance(v, str) else v for k, v in paso[1].items()}
                r = AIMessage(content="", tool_calls=[{"name": paso[0], "args": args, "id": "sim-1", "type": "tool_call"}])
        return ChatResult(generations=[ChatGeneration(message=r)])


def modelo_para(simulado: bool):
    """Devuelve una función rol → modelo (la que pide equipo.construir_equipo)."""
    if simulado:
        return lambda rol: Simulado(rol=rol)
    llm = modelo_real()
    return lambda rol: llm
