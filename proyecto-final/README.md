# Trabajo final · La plantilla

El enunciado, las fechas y la rúbrica están en [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md). Esta carpeta trae el punto de partida: **un equipo de agentes que ya funciona** (un supervisor, un agente de consultas y uno de acciones con aprobación humana), con pruebas, modo simulado y workflow de GitHub Actions. Usted lo adapta a su caso.

## 1. Elegir el caso y crear su repositorio (5 min)

Elija un caso del [banco de casos](casos/README.md): cada uno trae su `CASO.md` (herramientas sugeridas, peticiones para probar y una historia para empezar) y sus datos de prueba. Desde la carpeta del curso, con el entorno activado:

```bash
git pull
python proyecto-final/crear_proyecto.py --casos                       # la lista de casos
python proyecto-final/crear_proyecto.py ../mi-agente --caso mesa-ayuda
cd ../mi-agente
python -m pip install -r requirements.txt
python -m pytest -q                     # 16 pruebas en verde
```

Si ya creó su repositorio sin caso, ejecute el mismo comando con su ruta y `--caso`: solo agrega `CASO.md` y los datos del caso, sin sobrescribir nada.

Pruebe la demo sin llave:

```powershell
# PowerShell
$env:PYTHONPATH="src"; python -m agente "Busca Cien años de soledad y resérvalo para U001" --simulado
```

```bash
# macOS / Linux
PYTHONPATH=src python -m agente "Busca Cien años de soledad y resérvalo para U001" --simulado
```

El supervisor llama al agente de consultas, luego al de acciones, y el grafo **se pausa** para preguntarle si aprueba la reserva.

Súbalo a GitHub: cree un repositorio vacío en github.com y siga las instrucciones de "push an existing repository". En la pestaña **Actions** verá el workflow `Pruebas`.

## 2. Qué cambiar para su caso

| Archivo | Qué hace | Qué cambia usted |
|---|---|---|
| `src/agente/herramientas.py` | Las herramientas y qué agente tiene cuáles | **Casi todo:** sus herramientas (`@lectura` o `@escritura`) y `HERRAMIENTAS_POR_AGENTE` |
| `datos/` | Datos de prueba | Ya trae los de su caso (`--caso`); cambie `DATOS` en `herramientas.py` para que apunte a ellos |
| `instrucciones/` | Lo que sabe cada agente y el supervisor | Sus reglas, formato y contexto (sesión 3) |
| `src/agente/equipo.py` | El supervisor y la lista `AGENTES` | Los nombres y descripciones de sus agentes |
| `src/agente/modelo.py` | Modelo real o simulado | `GUION_SIMULADO` y `PALABRAS_DE_ACCION`, para que la demo sin llave use sus herramientas |
| `tests/` | Pruebas sin red | Pruebas de **sus** herramientas; ajuste las del equipo si cambia los agentes |
| `src/agente/agente.py` | Un agente con aprobación humana | Normalmente nada |

El orden recomendado: **una historia a la vez** con `/spec`, `/plan` y `/tarea` en OpenCode (sesión 5). La primera herramienta, para el lunes 14.

> El workflow `Pruebas` debe quedar en verde en cada push. Si escribe pruebas de aceptación antes de terminar la historia, márquelas con `@pytest.mark.xfail(reason="historia 0001 en curso")` y quite la marca con la última tarea.

## 3. Cómo usar OpenCode aquí

Abra OpenCode en su repositorio. Ya tiene los comandos `/spec`, `/plan`, `/tarea` y `/revisar` y un `AGENTS.md` inicial: complételo. Un ejemplo para empezar (agente Build):

```
Lee AGENTS.md y src/agente/herramientas.py. Quiero reemplazar las herramientas de la biblioteca por las de mi caso: <describa su caso en dos líneas>. Propón primero la lista de herramientas (nombre, qué hace, lectura o escritura) y a qué agente va cada una. No cambies código todavía.
```
