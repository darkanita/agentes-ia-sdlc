"""Crea el repositorio del trabajo final a partir de la plantilla.

Copia la plantilla (equipo de agentes, pruebas, workflow, README, ADR, USO_DE_IA, AGENTS),
la plantilla de HARNESS.md (sesión 4) y los comandos /spec, /plan, /tarea y /revisar (sesión 5).
Nunca sobrescribe un archivo que ya exista.

Con --caso, copia además el CASO.md y los datos de prueba de un caso del banco (proyecto-final/casos/).

Uso (desde la carpeta del curso):
    python proyecto-final/crear_proyecto.py ../mi-agente --caso mesa-ayuda   # carpeta nueva: crea el repositorio
    python proyecto-final/crear_proyecto.py ../mi-agente --caso inventario   # repositorio que ya existe: agrega lo que falte
    python proyecto-final/crear_proyecto.py --casos                          # lista los casos disponibles
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CURSO = AQUI.parent


def copiar_arbol(origen: Path, destino: Path) -> None:
    for f in sorted(origen.rglob("*")):
        if f.is_dir() or "__pycache__" in f.parts or ".pytest_cache" in f.parts:
            continue
        objetivo = destino / f.relative_to(origen)
        if objetivo.exists():
            print(f"  ya existe, no se toca: {objetivo.relative_to(destino)}")
            continue
        objetivo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, objetivo)
        print(f"  copiado: {objetivo.relative_to(destino)}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("destino", type=Path, nargs="?")
    p.add_argument("--caso", help="un caso del banco (vea --casos)")
    p.add_argument("--casos", action="store_true", help="lista los casos disponibles")
    a = p.parse_args()
    casos = sorted(d.name for d in (AQUI / "casos").iterdir() if (d / "CASO.md").exists())
    if a.casos or a.destino is None:
        print("Casos disponibles:\n  " + "\n  ".join(casos))
        return 0
    if a.caso and a.caso not in casos:
        print(f"No existe el caso '{a.caso}'. Casos disponibles:\n  " + "\n  ".join(casos))
        return 1
    destino = a.destino.expanduser().resolve()
    nuevo = not (destino / ".git").exists()
    if nuevo and destino.exists() and any(destino.iterdir()):
        print(f"{destino} existe, no está vacía y no es un repositorio de git. Elija otra carpeta.")
        return 1

    destino.mkdir(parents=True, exist_ok=True)
    print(f"{'Creando' if nuevo else 'Completando'} {destino}")
    copiar_arbol(AQUI / "plantilla", destino)
    harness = destino / "HARNESS.md"
    if not harness.exists():
        shutil.copy2(CURSO / "sesion-04" / "plantillas" / "HARNESS.md", harness)
        print("  copiado: HARNESS.md")
    if a.caso:
        print(f"Caso: {a.caso}")
        copiar_arbol(AQUI / "casos" / a.caso, destino)
    if nuevo:
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=destino, check=True)
    subprocess.run([sys.executable, str(CURSO / "sesion-05" / "preparar_practica.py"), str(destino)], check=True,
                   stdout=subprocess.DEVNULL)
    print("  copiados: .opencode/commands/ y specs/_plantillas/")
    if nuevo:
        subprocess.run(["git", "add", "-A"], cwd=destino, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "Plantilla del trabajo final"], cwd=destino, check=True)
        print("  primer commit hecho")
    if not a.caso:
        print("\nSin caso todavía. Elija uno con --casos y vuelva a ejecutar con --caso <nombre>.")
    print("\nSiga con proyecto-final/README.md: crear el entorno, correr las pruebas y subir el repositorio a GitHub.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
