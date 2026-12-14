# Sesión 6 — El equipo de agentes por dentro, y taller del trabajo final

**Lunes 14 de diciembre · 2 horas.** Requisito: `git pull` en la carpeta del curso.

## Objetivo

Salir de clase con **un caso elegido**, su repositorio creado y la **primera herramienta** empezada, con su especificación. Para eso: primero, qué es el trabajo final y elegir el caso; después, cómo está hecho el agente de ejemplo y cómo se adapta; y la mayor parte del tiempo, taller.

## Agenda

| Tiempo | Bloque | Material |
|---|---|---|
| 0:00 – 0:20 | **El trabajo final con un ejemplo completo** (mesa de ayuda: qué se entrega) y **elegir el caso** del banco de casos | [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md), [`proyecto-final/casos/`](../proyecto-final/casos/README.md) |
| 0:20 – 0:55 | **El equipo por dentro** y **multiagente con RAG** ([`multiagente-rag/`](multiagente-rag/README.md): un agente que busca en documentos con ChromaDB y cita la fuente): recorrido por la plantilla, agregar una herramienta con OpenCode y revisar las pruebas que genera | [`proyecto-final/`](../proyecto-final/README.md) |
| 0:55 – 2:00 | **Taller (65 min):** adaptar la plantilla a su caso | [`PASO_A_PASO.md`](PASO_A_PASO.md) |

## El trabajo final en una frase

**Elija un caso del [banco de casos](../proyecto-final/casos/README.md) y convierta el agente de ejemplo (una biblioteca) en un agente para ese caso, usando OpenCode.** Todo el detalle, en una página: [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md). Entrega: jueves 17, 11:59 p. m., sin presentación.

| Caso | El agente… |
|---|---|
| `mesa-ayuda` | consulta tickets y crea tickets |
| `inventario` | consulta existencias y registra pedidos |
| `taller-mecanico` | consulta disponibilidad y agenda citas |
| `tareas-equipo` | consulta tareas del sprint y las asigna |
| `gastos-viaje` | responde la política de gastos y registra gastos |
| `revision-pr` | resume pull requests y registra comentarios de revisión |
| `despliegues` | informa el estado de servicios y solicita despliegues |
| `indicadores-academicos` | el proyecto de las sesiones 2 a 5 |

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
