"""Demo 1 · Hablarle a un servidor MCP a mano, sin modelo de lenguaje.

Un cliente MCP hace tres cosas, y un agente no hace nada distinto:
    1. initialize   → se presentan cliente y servidor
    2. tools/list   → "¿qué herramientas tienes para mí?"
    3. tools/call   → "ejecuta esta herramienta con estos argumentos"

Uso:
    python sesion-04/demo/01_cliente_mcp.py                       # rol analista
    python sesion-04/demo/01_cliente_mcp.py --rol coordinador     # ¿qué cambia en la lista?
    python sesion-04/demo/01_cliente_mcp.py --rol invitado        # un rol que no existe
"""
import argparse
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from comun import PROYECTO, SERVIDOR


async def main(rol: str, proyecto: Path) -> None:
    # Cómo arrancar el servidor: un proceso aparte con el que hablamos por stdin/stdout.
    servidor = StdioServerParameters(command=sys.executable,
                                     args=[str(SERVIDOR), "--proyecto", str(proyecto)],
                                     env={"ROL": rol})

    async with stdio_client(servidor) as (leer, escribir), ClientSession(leer, escribir) as sesion:
        # 1 · initialize
        info = await sesion.initialize()
        print(f"Conectado a «{info.serverInfo.name}» con el rol «{rol}».\n")

        # 2 · tools/list: el servidor responde SOLO con las herramientas del rol.
        lista = await sesion.list_tools()
        print(f"tools/list → {len(lista.tools)} herramientas")
        for h in lista.tools:
            tipo = "lectura " if h.annotations and h.annotations.readOnlyHint else "ESCRITURA"
            parametros = ", ".join(h.inputSchema.get("properties", {}))
            print(f"  [{tipo}] {h.name}({parametros})")
            print(f"            {h.description.splitlines()[0]}")
        nombres = {h.name for h in lista.tools}

        # 3 · tools/call: ejecutar una herramienta.
        if "tasa_aprobacion" in nombres:
            print("\ntools/call → tasa_aprobacion(Cálculo I, 2026-1)")
            r = await sesion.call_tool("tasa_aprobacion", {"asignatura": "Cálculo I", "periodo": "2026-1"})
            print(f"  isError={r.isError} · {r.content[0].text}")

            # Un error no tumba nada: vuelve como resultado con isError=True (una observación).
            print("\ntools/call → tasa_aprobacion(Cálculo I, 2024-1)")
            r = await sesion.call_tool("tasa_aprobacion", {"asignatura": "Cálculo I", "periodo": "2024-1"})
            print(f"  isError={r.isError} · {r.content[0].text}")

        # ¿Y si el cliente pide una herramienta que su rol no ve? El servidor no la tiene.
        if "promedio_estudiante" not in nombres:
            print("\ntools/call → promedio_estudiante(E10001)   (no está en la lista de este rol)")
            r = await sesion.call_tool("promedio_estudiante", {"codigo_estudiante": "E10001"})
            print(f"  isError={r.isError} · {r.content[0].text}")
        else:
            print("\ntools/call → promedio_estudiante(E10001)")
            r = await sesion.call_tool("promedio_estudiante", {"codigo_estudiante": "E10001"})
            print(f"  isError={r.isError} · {r.content[0].text}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--rol", default="analista")
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    a = p.parse_args()
    asyncio.run(main(a.rol, a.proyecto.expanduser().resolve()))
