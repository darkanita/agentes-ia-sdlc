# <Nombre de su agente>

<!-- Reemplace todo lo que está entre < > y borre estos comentarios. -->

**Autor(a):** <nombre(s)> · **Curso:** Fundamentos de agentes de IA y sistemas multiagente

## El caso

<Un párrafo: quién lo usaría, qué problema le resuelve y qué hace el agente. Solo datos de prueba.>

## Cómo está hecho

Un equipo de agentes en LangGraph, a partir de la plantilla del curso (`proyecto-final/plantilla`):

```mermaid
graph TD
    START([inicio]) --> supervisor
    supervisor -. consultas .-> consultas[consultas<br/>solo lectura]
    supervisor -. acciones .-> acciones[acciones<br/>escritura con aprobación]
    supervisor -. FIN .-> END([fin])
    consultas --> supervisor
    acciones --> supervisor
```

| Agente | Herramientas | Tipo |
|---|---|---|
| `<agente>` | `<herramienta>` | lectura / escritura |

La decisión de arquitectura está en [`ADR.md`](ADR.md); el harness, en [`HARNESS.md`](HARNESS.md); la especificación, en [`specs/`](specs/).

## Cómo ejecutarlo

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1   ·   macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q                       # sin llave ni red
```

```bash
# macOS / Linux
PYTHONPATH=src python -m agente "<una petición de ejemplo>" --simulado
```

```powershell
# PowerShell
$env:PYTHONPATH="src"; python -m agente "<una petición de ejemplo>" --simulado
```

Con un modelo real: copie `.env.ejemplo` como `.env`, ponga su llave de Groq u OpenRouter (gratis) y quite `--simulado`.

## Ejemplo de ejecución

```
<pegue aquí la salida de una ejecución: una consulta y una acción que pide aprobación>
```
