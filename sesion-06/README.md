# Sesión 6 — El equipo de agentes por dentro, y taller del trabajo final

**Lunes 14 de diciembre · 2 horas.** Requisito: su repositorio del trabajo final creado con la plantilla (sesión 5) y `git pull` en la carpeta del curso.

## Objetivo

Salir de clase con **su caso dentro de la plantilla** y la **primera herramienta** funcionando, con su especificación y sus pruebas. Para eso: primero, qué se entrega exactamente; después, cómo está hecho el equipo de agentes y cómo se adapta; y la mayor parte del tiempo, taller.

## Agenda

| Tiempo | Bloque | Material |
|---|---|---|
| 0:00 – 0:10 | **El trabajo final:** qué se entrega, cómo se evalúa y dónde debería estar hoy | [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md) |
| 0:10 – 0:45 | **El equipo por dentro:** recorrido por la plantilla, agregar una herramienta con OpenCode y revisar las pruebas que genera | [`proyecto-final/`](../proyecto-final/README.md) |
| 0:45 – 2:00 | **Taller (75 min):** adaptar la plantilla a su caso | [`PASO_A_PASO.md`](PASO_A_PASO.md) |

## Qué se entrega (resumen)

**Jueves 17 de diciembre, 11:59 p. m.**, con la etiqueta `entrega-final` en GitHub y el enlace en el canal del curso. Sin presentación: se evalúa el repositorio.

| Entregable | Individual | En pareja |
|---|---|---|
| Historia completa en `specs/`: `HISTORIA.md`, `SPEC.md` aprobada, `PLAN.md` y un commit por tarea | 1 | 2 |
| Herramientas propias con pruebas (al menos una de escritura, con aprobación) | 2 | 3 |
| Equipo adaptado: herramientas repartidas, instrucciones de su caso y `ADR.md` | ✔ | ✔ |
| `python -m pytest -q` sin llave y el workflow `Pruebas` en verde | ✔ | ✔ |
| `README.md`, `AGENTS.md`, `HARNESS.md` y `USO_DE_IA.md` (con hoja de ruta de adopción) | ✔ | ✔ |

Rúbrica: especificación 20 · herramientas 30 · equipo adaptado 20 · pruebas y CI 10 · documentos y uso responsable 20. Hasta 10 puntos extra (MCP, RAG, evaluación con el modelo real, una historia o un agente más, video de la demo).

## ¿Dónde debería estar?

| Al terminar | Debería tener |
|---|---|
| Hoy, lunes 14 | Su caso en la plantilla (datos, agentes, instrucciones) y la **primera herramienta** con SPEC, PLAN y pruebas |
| Miércoles 16 | Las **dos herramientas** (o tres en pareja) con pruebas, la demo `--simulado` con su caso y el **CI en verde** |
| Jueves 17 (clase) | `README.md`, `ADR.md`, `USO_DE_IA.md`, `HARNESS.md` actualizado y la lista de verificación de `TRABAJO_FINAL.md` |

## La plantilla en un dibujo

```mermaid
graph TD
    START([petición]) --> supervisor
    supervisor -. consultas .-> consultas[agente consultas<br/>solo lectura]
    supervisor -. acciones .-> acciones[agente acciones<br/>puede escribir]
    acciones -. herramienta de escritura .-> aprobar[aprobar ⏸<br/>interrupt]
    supervisor -. FIN .-> END([respuesta])
    consultas --> supervisor
    acciones --> supervisor
```

| Archivo | Qué hace | ¿Lo cambia? |
|---|---|---|
| `src/agente/herramientas.py` | Las herramientas (`@lectura` o `@escritura`) y `HERRAMIENTAS_POR_AGENTE` | **Sí: es su trabajo principal** |
| `datos/` | Datos de prueba | Sí: los de su caso |
| `instrucciones/` | Un archivo por agente y uno para el supervisor | Sí |
| `src/agente/equipo.py` | El supervisor, `AGENTES`, el tablero y los frenos | Solo `AGENTES` (nombres y descripciones) |
| `src/agente/modelo.py` | Modelo real o simulado | `GUION_SIMULADO` y `PALABRAS_DE_ACCION` |
| `tests/test_herramientas.py` | Pruebas de las herramientas | Sí: las de **sus** herramientas |
| `tests/test_equipo.py` | Pruebas del equipo con herramientas falsas | No |
| `src/agente/agente.py` | Un agente con aprobación humana | No |
