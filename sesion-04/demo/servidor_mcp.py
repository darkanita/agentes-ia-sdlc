"""Servidor MCP del proyecto indicadores, con permisos por rol.

MCP (Model Context Protocol) es un estándar para ofrecer herramientas a cualquier agente:
este mismo servidor lo usan OpenCode (dirección 1) y nuestro agente de LangGraph (dirección 2).

    agente (cliente MCP) ──tools/list──▶ servidor ──▶ "estas son las herramientas para su rol"
                         ──tools/call──▶ servidor ──▶ ejecuta la función y devuelve el resultado

Uso (normalmente no se ejecuta a mano: lo arranca el cliente y le habla por stdin/stdout):
    python sesion-04/demo/servidor_mcp.py --proyecto ../practica-indicadores --rol analista

El rol también puede llegar en la variable de entorno ROL (así lo pasan OpenCode y el agente).
"""
from __future__ import annotations

import argparse
import logging
import os
import re
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

RAIZ = Path(__file__).resolve().parents[2]
PROYECTO = RAIZ / "proyectos" / "indicadores"

# ─────────────────────── Política de acceso (RBAC) ───────────────────────
# Qué herramientas ve cada rol. Un rol que no está aquí no ve NINGUNA: negar por defecto.
POLITICA = {
    "analista": {"listar_opciones", "tasa_aprobacion", "tasa_desercion", "guardar_reporte"},
    "coordinador": {"listar_opciones", "tasa_aprobacion", "tasa_desercion", "guardar_reporte",
                    "promedio_estudiante"},
}

# Las anotaciones le cuentan al cliente qué tipo de herramienta es. Son pistas, no garantías.
LECTURA = ToolAnnotations(readOnlyHint=True)
ESCRITURA = ToolAnnotations(readOnlyHint=False, destructiveHint=False)

# En stdio, stdout es el canal del protocolo: un print() lo rompe. Los mensajes van a stderr.
log = logging.getLogger("servidor-indicadores")


def crear_servidor(proyecto: Path = PROYECTO, rol: str = "analista") -> FastMCP:
    """Crea el servidor con SOLO las herramientas que el rol tiene permitidas."""
    sys.path.insert(0, str(proyecto / "src"))
    from indicadores import calculos as k
    from indicadores.datos import cargar_calificaciones, cargar_matriculas

    cal = cargar_calificaciones(proyecto / "datos" / "calificaciones.csv")
    mat = cargar_matriculas(proyecto / "datos" / "matriculas.csv")
    permitidas = POLITICA.get(rol, set())
    servidor = FastMCP("indicadores", log_level="WARNING")

    def registrar(anotaciones: ToolAnnotations):
        """Decorador: registra la función como herramienta solo si el rol la tiene permitida."""
        def decorar(funcion):
            if funcion.__name__ in permitidas:
                servidor.tool(annotations=anotaciones)(funcion)
            return funcion
        return decorar

    # El docstring de cada función es la descripción que verá el modelo (como @tool en la sesión 3).

    @registrar(LECTURA)
    def listar_opciones() -> dict:
        """Programas, asignaturas, periodos y cohortes disponibles en los datos."""
        return {"programas": k.programas(cal), "asignaturas": k.asignaturas(cal),
                "periodos": k.periodos(cal), "cohortes": sorted({m.cohorte for m in mat})}

    @registrar(LECTURA)
    def tasa_aprobacion(asignatura: str, periodo: str, programa: str | None = None) -> float:
        """Proporción (0 a 1) de estudiantes que aprobaron una asignatura en un periodo.
        Opcionalmente, solo los de un programa."""
        return k.tasa_aprobacion(cal, asignatura, periodo, programa)

    @registrar(LECTURA)
    def tasa_desercion(programa: str, cohorte: str, periodo: str) -> float:
        """Proporción (0 a 1) de una cohorte de un programa que desertó en un periodo."""
        return k.tasa_desercion(mat, programa, cohorte, periodo)

    @registrar(LECTURA)
    def promedio_estudiante(codigo_estudiante: str, periodo: str | None = None) -> float:
        """Promedio ponderado (0 a 5) de un estudiante. Dato personal: solo para coordinación."""
        return k.promedio_ponderado(cal, codigo_estudiante, periodo)

    @registrar(ESCRITURA)
    def guardar_reporte(nombre: str, contenido: str) -> str:
        """Guarda un reporte en Markdown en la carpeta reportes/ del proyecto.
        nombre: solo minúsculas, números, guiones y guion bajo (sin extensión)."""
        # El servidor valida sus entradas: nunca confíe en que el modelo mande algo sensato.
        if not re.fullmatch(r"[a-z0-9_-]{1,40}", nombre):
            raise ValueError("Nombre inválido: use solo minúsculas, números, '-' y '_' (máximo 40).")
        carpeta = proyecto / "reportes"
        carpeta.mkdir(exist_ok=True)
        ruta = carpeta / f"{nombre}.md"
        ruta.write_text(contenido, encoding="utf-8")
        log.warning("reporte guardado en %s", ruta)
        return f"Reporte guardado en reportes/{nombre}.md"

    log.warning("rol=%s · herramientas: %s", rol, ", ".join(sorted(permitidas)) or "ninguna")
    return servidor


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--proyecto", type=Path, default=PROYECTO)
    p.add_argument("--rol", default=os.getenv("ROL", "analista"))
    a = p.parse_args()
    logging.basicConfig(stream=sys.stderr, level=logging.WARNING, format="[servidor] %(message)s")
    crear_servidor(a.proyecto.expanduser().resolve(), a.rol).run()  # transporte stdio por defecto


if __name__ == "__main__":
    main()
