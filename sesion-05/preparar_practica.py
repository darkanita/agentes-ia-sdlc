"""Prepara un repositorio para el flujo historia → SPEC → PLAN → tareas de la sesión 5.

Copia (sin sobrescribir lo que ya exista):
  .opencode/commands/   los comandos /spec, /plan, /tarea y /revisar de OpenCode
  specs/_plantillas/    las plantillas HISTORIA.md, SPEC.md y PLAN.md
  specs/0001-alertas/   la historia de usuario de la práctica   (solo con --historia)
  tests/test_alertas.py las pruebas de aceptación                (solo con --pruebas)

Uso (desde la carpeta del curso):
    python sesion-05/preparar_practica.py ../practica-indicadores --historia
    python sesion-05/preparar_practica.py ../practica-indicadores --pruebas        # en el paso 5
    python sesion-05/preparar_practica.py ../repositorio-de-su-pareja              # para su caso
"""
import argparse
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def copiar(origen: Path, destino: Path) -> None:
    if destino.exists():
        print(f"  ya existe, no se toca: {destino}")
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(origen, destino)
    print(f"  copiado: {destino}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("destino", type=Path, help="carpeta del repositorio (por ejemplo ../practica-indicadores)")
    p.add_argument("--historia", action="store_true", help="copia la historia 0001-alertas de la práctica")
    p.add_argument("--pruebas", action="store_true", help="copia las pruebas de aceptación a tests/")
    a = p.parse_args()
    destino = a.destino.expanduser().resolve()
    if not (destino / ".git").exists():
        print(f"{destino} no es un repositorio de git. ¿Es la carpeta correcta?")
        return 1

    print(f"Preparando {destino}")
    for f in sorted((AQUI / "opencode" / "commands").glob("*.md")):
        copiar(f, destino / ".opencode" / "commands" / f.name)
    for f in sorted((AQUI / "plantillas").glob("*.md")):
        copiar(f, destino / "specs" / "_plantillas" / f.name)
    if a.historia:
        copiar(AQUI / "historia" / "0001-alertas" / "HISTORIA.md", destino / "specs" / "0001-alertas" / "HISTORIA.md")
    if a.pruebas:
        copiar(AQUI / "laboratorio" / "test_alertas.py", destino / "tests" / "test_alertas.py")
    print("Listo. Abra OpenCode en esa carpeta: los comandos aparecen al escribir /")
    return 0


if __name__ == "__main__":
    sys.exit(main())
