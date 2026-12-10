# Sesión 5 — De la historia de usuario a la especificación y al plan, con agentes de código

**90 minutos.** Requisito: `git pull` en la carpeta del curso y su `practica-indicadores` con las pruebas en verde.

## Objetivo

Hasta ahora le pedíamos cosas al agente de código con un prompt. Hoy trabajamos como un equipo de desarrollo: **primero se decide qué y por qué; después el agente propone cómo**, en pasos pequeños que una persona revisa.

```mermaid
graph LR
    H[Historia<br/>quién, qué, para qué] --> S[SPEC<br/>reglas, interfaz,<br/>preguntas abiertas]
    S -- la persona responde<br/>y aprueba --> P[PLAN<br/>tareas pequeñas<br/>con su prueba]
    P --> T[Tarea por tarea<br/>prueba primero]
    T --> R[Revisión<br/>contra la SPEC]
    R --> C[commit]
```

| Artefacto | Quién decide | Qué hace el agente |
|---|---|---|
| **Historia** (`HISTORIA.md`) | Quien necesita la funcionalidad | Nada: la escribe una persona |
| **Especificación** (`SPEC.md`) | La persona aprueba | Propone reglas e interfaz y, sobre todo, **encuentra las preguntas abiertas** |
| **Plan** (`PLAN.md`) | La persona aprueba | Divide en tareas pequeñas, cada una con su prueba |
| **Tareas** | La persona revisa cada cambio | Escribe la prueba, muestra que falla, escribe el código, corre todo |
| **Revisión** | La persona hace el commit | Compara los cambios con la SPEC |

> **Idea central:** el agente es muy bueno llenando huecos, y ese es el problema. Si la historia no dice qué pasa en el caso borde, el agente lo decide por usted, en silencio. La SPEC obliga a que esas decisiones sean **visibles** y las tome una persona.

## Agenda

| Tiempo | Bloque | Material |
|---|---|---|
| 0:00 – 0:05 | Entorno | `git pull` |
| 0:05 – 0:15 | ¿Por qué especificar si el agente programa? | Presentación |
| 0:15 – 0:40 | **Práctica guiada:** la historia "Asignaturas en alerta", de la historia al plan, en `practica-indicadores` (pasos 1 a 4; la docente muestra `/tarea` y `/revisar`) | [`PASO_A_PASO.md`](PASO_A_PASO.md) |
| 0:40 – 0:55 | **El trabajo final:** qué se entrega, fechas, rúbrica y la plantilla | [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md), [`proyecto-final/`](../proyecto-final/README.md) |
| 0:55 – 1:30 | **Taller:** su repositorio con la plantilla y la historia, SPEC y PLAN de su primera herramienta | Paso 8 de [`PASO_A_PASO.md`](PASO_A_PASO.md) |

**90 minutos.** Los pasos 5 a 7 del paso a paso (pruebas de aceptación, `/tarea`, `/revisar`) quedan para practicar en casa con `practica-indicadores`, o directamente en su trabajo final.

## Qué hay en esta carpeta

| Archivo | Para qué |
|---|---|
| `historia/0001-alertas/HISTORIA.md` | La historia de la práctica. Incompleta a propósito |
| `historia/RESPUESTAS.md` | Las respuestas de la coordinadora. **No lo abra hasta el paso 3** |
| `opencode/commands/` | Cuatro comandos de OpenCode: `/spec`, `/plan`, `/tarea` y `/revisar` |
| `plantillas/` | `HISTORIA.md`, `SPEC.md` y `PLAN.md` para su caso |
| `preparar_practica.py` | Copia los comandos, las plantillas y la historia a un repositorio |
| `laboratorio/test_alertas.py` | Las pruebas de aceptación de la historia: la definición de "terminado" |

## Los comandos de OpenCode

Un comando es un prompt guardado en `.opencode/commands/<nombre>.md` que se ejecuta escribiendo `/<nombre>` en OpenCode. Dentro del archivo, `$ARGUMENTS` es todo lo que se escribe después del comando, y `$1`, `$2` son las palabras por separado.

| Comando | Agente | Qué hace | Qué NO hace |
|---|---|---|---|
| `/spec specs/0001-alertas` | Build | Escribe `SPEC.md` y lista las preguntas abiertas | No decide las respuestas ni toca código |
| `/plan specs/0001-alertas` | Build | Escribe `PLAN.md` con tareas pequeñas | Se detiene si la SPEC no está aprobada |
| `/tarea specs/0001-alertas T1` | Build | Prueba primero, la muestra fallar, código mínimo, corre todo | No hace commit ni otras tareas |
| `/revisar specs/0001-alertas` | Plan | Compara `git diff` con la SPEC, criterio por criterio | No modifica nada |

Ábralos: son texto. Escribir buenos comandos es escribir buenas instrucciones (sesión 3), pero reutilizables por todo el equipo.

### La versión industrial

[GitHub Spec Kit](https://github.github.com/spec-kit/) hace este mismo flujo (especificar, planear, dividir en tareas, implementar) con más pasos y plantillas, y funciona con OpenCode. Necesita `uv`. Lo de hoy es una versión mínima para entender las ideas; si su equipo adopta Spec Kit, las reconocerá.
