"""Revisa si su repositorio del trabajo final está listo para entregar.

    python proyecto-final/verificar_entrega.py ../mi-agente
    python proyecto-final/verificar_entrega.py ../mi-agente --plantilla-propia     # opción C

No cambia nada en su repositorio: solo lee archivos y ejecuta las pruebas.
  ✅ listo · ⚠️ revíselo (puede estar bien) · ❌ falta para entregar
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

RESULTADOS: list[tuple[str, str, str]] = []


def marcar(estado: str, criterio: str, detalle: str) -> None:
    RESULTADOS.append((estado, criterio, detalle))


def leer(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8", errors="ignore") if ruta.exists() else ""


def git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


# Textos de la plantilla que deben desaparecer cuando el documento está lleno
SIN_LLENAR = {
    "README.md": ["<Nombre de su agente>", "<Un párrafo", "<pegue aquí", "<una petición de ejemplo>", "<nombre(s)>"],
    "ADR.md": ["<qué tiene que resolver", "<cuál y cómo", "<qué gana y qué cuesta"],
    "USO_DE_IA.md": ["<prompt o /comando>", "<Qué propuso el agente", "<Qué hizo mal", "<Si su equipo adoptara"],
    "HARNESS.md": ["PLANTILLA DEL HITO 2", "**Caso:** <!--"],
    "CASO.md": ["<nombre de su caso>", "<persona y lugar ficticio>"],
}
BIBLIOTECA = ["buscar_libros", "reservar_libro", "García Márquez", "Cien años de soledad"]


def revisar_documentos(repo: Path, propia: bool) -> None:
    for nombre, marcas in SIN_LLENAR.items():
        texto = leer(repo / nombre)
        criterio = "Especificación" if nombre == "CASO.md" else "Documentos"
        if not texto:
            marcar("❌", criterio, f"Falta {nombre}")
            continue
        pendientes = [m for m in marcas if m in texto]
        if pendientes:
            marcar("❌", criterio, f"{nombre} todavía tiene texto de la plantilla: {pendientes[0]!r}")
        elif len(texto.split()) < 60:
            marcar("⚠️", criterio, f"{nombre} es muy corto ({len(texto.split())} palabras)")
        else:
            marcar("✅", criterio, f"{nombre} lleno")
    uso = leer(repo / "USO_DE_IA.md")
    if uso and not re.search(r"hoja de ruta", uso, re.I):
        marcar("❌", "Documentos", "USO_DE_IA.md no tiene la sección «Hoja de ruta de adopción»")


def revisar_especificacion(repo: Path) -> None:
    historias = [d for d in (repo / "specs").glob("*") if d.is_dir() and not d.name.startswith("_")]
    if not historias:
        marcar("❌", "Especificación", "No hay ninguna carpeta en specs/ (por ejemplo specs/0001-mi-historia/)")
        return
    for d in historias:
        faltan = [f for f in ("HISTORIA.md", "SPEC.md", "PLAN.md") if not (d / f).exists()]
        if faltan:
            marcar("❌", "Especificación", f"specs/{d.name}: faltan {', '.join(faltan)}")
        else:
            marcar("✅", "Especificación", f"specs/{d.name}: HISTORIA, SPEC y PLAN")
    commits = git(repo, "rev-list", "--count", "HEAD")
    if commits and int(commits) >= 4:
        marcar("✅", "Especificación", f"{commits} commits (uno por tarea del plan)")
    else:
        marcar("⚠️", "Especificación", f"Solo {commits or 0} commits: se espera uno por tarea del plan")


def revisar_herramientas(repo: Path, propia: bool) -> None:
    codigo = leer(repo / "src" / "agente" / "herramientas.py")
    if propia:
        todo = "\n".join(leer(p) for p in (repo / "src").rglob("*.py")) if (repo / "src").exists() else \
            "\n".join(leer(p) for p in repo.rglob("*.py") if ".venv" not in p.parts)
        if re.search(r"interrupt\(|HumanInTheLoop|aprob", todo, re.I):
            marcar("✅", "Herramientas", "Hay aprobación humana en el código (revisión manual de la docente)")
        else:
            marcar("⚠️", "Herramientas", "No encontré aprobación humana (interrupt, HumanInTheLoop…): revise lo mínimo de la opción C")
        return
    if not codigo:
        marcar("❌", "Herramientas", "No encontré src/agente/herramientas.py (¿es la opción C? use --plantilla-propia)")
        return
    lectura = re.findall(r"@lectura\s*\n\s*def\s+(\w+)", codigo)
    escritura = re.findall(r"@escritura\s*\n\s*def\s+(\w+)", codigo)
    propias = [h for h in lectura + escritura if h not in BIBLIOTECA]
    if len(propias) >= 2:
        marcar("✅", "Herramientas", f"{len(propias)} herramientas propias: {', '.join(propias)}")
    else:
        marcar("❌", "Herramientas", f"Se esperan al menos 2 herramientas de su caso (hay {len(propias)}: {', '.join(propias) or 'ninguna'})")
    if any(h not in BIBLIOTECA for h in escritura):
        marcar("✅", "Herramientas", "Al menos una herramienta de escritura (pide aprobación)")
    else:
        marcar("❌", "Herramientas", "Falta una herramienta @escritura de su caso")
    if any(h in codigo for h in ("buscar_libros", "reservar_libro")):
        marcar("⚠️", "Herramientas", "Todavía están las herramientas de la biblioteca en herramientas.py")
    pruebas = leer(repo / "tests" / "test_herramientas.py")
    sin_prueba = [h for h in propias if h not in pruebas]
    if propias and not sin_prueba:
        marcar("✅", "Herramientas", "Cada herramienta aparece en tests/test_herramientas.py")
    elif propias:
        marcar("❌", "Herramientas", f"Sin pruebas en tests/test_herramientas.py: {', '.join(sin_prueba)}")


def revisar_equipo(repo: Path, propia: bool) -> None:
    if propia:
        return
    modelo = leer(repo / "src" / "agente" / "modelo.py")
    if any(b in modelo for b in BIBLIOTECA):
        marcar("❌", "Equipo", "GUION_SIMULADO de modelo.py todavía usa la biblioteca: la demo debe usar su caso")
    elif modelo:
        marcar("✅", "Equipo", "La demo simulada usa su caso")
    instrucciones = " ".join(leer(p) for p in (repo / "instrucciones").glob("*.md"))
    if re.search(r"biblioteca|libro", instrucciones, re.I):
        marcar("⚠️", "Equipo", "Las instrucciones de los agentes todavía hablan de la biblioteca o de libros")
    datos = [p.name for p in (repo / "datos").glob("*")] if (repo / "datos").exists() else []
    if datos and datos != ["biblioteca.json"]:
        marcar("✅", "Equipo", f"Datos de su caso: {', '.join(d for d in datos if d != 'biblioteca.json')}")
    else:
        marcar("❌", "Equipo", "datos/ solo tiene biblioteca.json: faltan los datos inventados de su caso")


def revisar_pruebas(repo: Path) -> None:
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=repo,
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        marcar("❌", "Pruebas", "Las pruebas tardaron más de 5 minutos")
        return
    resumen = (r.stdout.strip().splitlines() or ["(sin salida)"])[-1]
    if r.returncode == 0:
        marcar("✅", "Pruebas", f"python -m pytest -q → {resumen}")
    else:
        marcar("❌", "Pruebas", f"python -m pytest -q → {resumen}")


def revisar_seguridad_y_entrega(repo: Path) -> None:
    rastreados = git(repo, "ls-files").splitlines()
    if not rastreados and not (repo / ".git").exists():
        marcar("❌", "Entrega", "La carpeta no es un repositorio git")
        return
    if any(Path(f).name == ".env" for f in rastreados):
        marcar("❌", "Seguridad", ".env está en el repositorio: git rm --cached .env y cambie su llave")
    else:
        marcar("✅", "Seguridad", ".env no está en el repositorio")
    llaves = [f for f in rastreados if (repo / f).is_file() and (repo / f).stat().st_size < 500_000
              and re.search(r"(gsk_[A-Za-z0-9]{20,}|sk-or-v1-[a-f0-9]{20,}|sk-[A-Za-z0-9]{32,})", leer(repo / f))]
    if llaves:
        marcar("❌", "Seguridad", f"Parece haber una llave en: {', '.join(llaves[:3])}")
    pendientes = git(repo, "status", "--porcelain")
    if pendientes:
        marcar("⚠️", "Entrega", f"Hay {len(pendientes.splitlines())} archivos sin commit (git add -A; git commit)")
    remoto = git(repo, "remote", "get-url", "origin")
    if not remoto:
        marcar("❌", "Entrega", "No hay remoto origin: cree el repositorio en GitHub y haga git push")
        return
    marcar("✅", "Entrega", f"Remoto: {remoto}")
    if git(repo, "tag", "--list", "entrega-final"):
        en_github = git(repo, "ls-remote", "--tags", "origin", "entrega-final")
        if en_github:
            local = git(repo, "rev-list", "-n", "1", "entrega-final")
            cabeza = git(repo, "rev-parse", "HEAD")
            if local == cabeza:
                marcar("✅", "Entrega", "La etiqueta entrega-final está en GitHub y apunta al último commit")
            else:
                marcar("⚠️", "Entrega", "La etiqueta no apunta al último commit: git tag -f entrega-final; git push -f origin entrega-final")
        else:
            marcar("❌", "Entrega", "La etiqueta existe pero no está en GitHub: git push origin entrega-final")
    else:
        marcar("⚠️", "Entrega", "Aún no hay etiqueta entrega-final (es lo último: git tag entrega-final; git push origin entrega-final)")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("repo", type=Path, help="carpeta de su repositorio del trabajo final")
    p.add_argument("--plantilla-propia", action="store_true", help="opción C: no revisa la estructura de la plantilla")
    p.add_argument("--sin-pruebas", action="store_true", help="no ejecutar pytest")
    a = p.parse_args()
    repo = a.repo.resolve()
    if not repo.is_dir():
        print(f"No existe la carpeta {repo}")
        return 2
    revisar_especificacion(repo)
    revisar_herramientas(repo, a.plantilla_propia)
    revisar_equipo(repo, a.plantilla_propia)
    revisar_documentos(repo, a.plantilla_propia)
    if not a.sin_pruebas:
        revisar_pruebas(repo)
    revisar_seguridad_y_entrega(repo)

    print(f"\nVerificación de la entrega · {repo.name}\n")
    for criterio in ["Herramientas", "Especificación", "Equipo", "Documentos", "Pruebas", "Seguridad", "Entrega"]:
        filas = [r for r in RESULTADOS if r[1] == criterio]
        if filas:
            print(f"  {criterio}")
            for estado, _, detalle in filas:
                print(f"    {estado} {detalle}")
    faltan = sum(r[0] == "❌" for r in RESULTADOS)
    revisar = sum(r[0] == "⚠️" for r in RESULTADOS)
    print(f"\n  {faltan} por resolver · {revisar} para revisar · {sum(r[0] == '✅' for r in RESULTADOS)} listos")
    print("  Esto es una ayuda: la nota la da la rúbrica de TRABAJO_FINAL.md." if faltan == 0
          else "  Empiece por los ❌ de Herramientas y Pruebas: valen más en la rúbrica.")
    return 1 if faltan else 0


if __name__ == "__main__":
    sys.exit(main())
