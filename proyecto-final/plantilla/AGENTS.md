# AGENTS.md

<!-- Complételo con la plantilla de la sesión 3 (sesion-03/plantillas/AGENTS.md del curso). -->

## Qué es este proyecto
Un equipo de agentes en LangGraph (supervisor + agentes) para <su caso>. Datos de prueba.

## Estructura
- `src/agente/herramientas.py` — las herramientas (aquí van casi todos los cambios) y qué agente tiene cuáles.
- `src/agente/agente.py` — un agente: modelo ⇄ herramientas con aprobación humana. Normalmente no se toca.
- `src/agente/equipo.py` — el supervisor y los agentes del equipo.
- `src/agente/modelo.py` — el modelo real o el simulado (GUION_SIMULADO).
- `instrucciones/` — las instrucciones de cada agente y del supervisor.
- `specs/` — historias, SPEC y PLAN (sesión 5).
- `tests/` — pruebas con un LLM falso, sin red.

## Comandos
- Todas las pruebas: `python -m pytest -q`
- Demo sin llave (PowerShell): `$env:PYTHONPATH="src"; python -m agente "<petición>" --simulado`
- Demo sin llave (macOS/Linux): `PYTHONPATH=src python -m agente "<petición>" --simulado`

## Reglas
- Cada herramienta nueva lleva `@lectura` o `@escritura` y sus pruebas, incluidos los errores.
- Los errores de las herramientas son `ValueError` con un mensaje que el modelo pueda leer.
- Para corregir un error: primero una prueba que falle.
- Las pruebas nunca usan red ni llaves.

## Lo que NO se hace
- No leer, mostrar ni modificar `.env`.
- No usar datos reales de personas ni de la institución.
- No desactivar ni debilitar pruebas para que pasen.
- No hacer `git push` sin que se pida.
