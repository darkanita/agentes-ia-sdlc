# Trabajo final · Un equipo de agentes para su caso, construido con agentes de código

**Individual o en pareja.** Fecha límite: **jueves 17 de diciembre de 2026, 11:59 p. m.** (después de la última clase). No hay presentación: se evalúa el repositorio.

Usted adapta **la plantilla del curso** ([`proyecto-final/`](proyecto-final/README.md)) a **su caso**: un equipo de agentes en LangGraph que **ya funciona** (supervisor, agente de consultas y agente de acciones con aprobación humana, pruebas, modo simulado y GitHub Actions). Lo nuevo que usted construye son **sus herramientas** y **su especificación**, con OpenCode como agente de código.

No se espera un producto grande: se espera uno **pequeño, especificado, con controles y con pruebas**.

## Calendario: cada clase tiene tiempo de taller

| Fecha | Clase | Taller en clase | Al terminar el día debería tener |
|---|---|---|---|
| **Jueves 10 dic** (90 min) | Historia → SPEC → PLAN con OpenCode · este enunciado | **35 min** | Su repositorio creado con la plantilla y la historia de su primera herramienta |
| **Lunes 14 dic** (2 h) | El equipo de agentes por dentro: la plantilla, el supervisor y la aprobación | **75 min** | Su caso en la plantilla y la primera herramienta con SPEC, PLAN y pruebas |
| **Miércoles 16 dic** (90 min) | Evaluación, CI y seguridad (lista de verificación) | **60 min** | Las dos herramientas con pruebas y el CI en verde |
| **Jueves 17 dic** (2 h) | Taller final | **toda la clase** | README, ADR, `USO_DE_IA.md` y revisión final |
| **Jueves 17 dic, 11:59 p. m.** | — | — | **Entrega** |

## Qué entrega

| # | Entregable | Individual | En pareja |
|---|---|---|---|
| 1 | **Una historia completa** en `specs/`: `HISTORIA.md`, `SPEC.md` aprobada (sin preguntas abiertas) y `PLAN.md`, implementada con un **commit por tarea** (sesión 5) | 1 historia | 2 historias, una por persona |
| 2 | **Herramientas propias** de su caso en `src/agente/herramientas.py`, cada una con buena descripción, errores legibles y sus pruebas. **Al menos una de escritura**, que pide aprobación (sesiones 2 a 4) | 2 herramientas | 3 herramientas |
| 3 | **El equipo adaptado:** las herramientas repartidas entre los agentes, sus instrucciones en `instrucciones/` y un `ADR.md` de 5 líneas que justifique la arquitectura (sesiones 4 y 6) | ✔ | ✔ |
| 4 | **Pruebas y CI:** `python -m pytest -q` pasa sin llave ni red y el workflow `Pruebas` está en verde (la plantilla ya lo trae) | ✔ | ✔ |
| 5 | **Documentos:** `README.md` (el caso, cómo ejecutarlo y un ejemplo de ejecución con una consulta, una petición que el agente rechaza o pregunta y una acción que pide aprobación), `AGENTS.md` y `HARNESS.md` actualizados, y `USO_DE_IA.md` con su **hoja de ruta de adopción** | ✔ | `USO_DE_IA.md` con una sección por persona |

Y el día de la entrega:

```bash
git tag entrega-final
git push origin entrega-final
```

El repositorio va en GitHub (público, o privado con acceso para `darkanita`). Envíe el enlace por el canal del curso antes de la fecha límite. Lo que se suba después de la etiqueta no se evalúa.

### Las reglas que no se negocian

- **Solo datos de prueba o sintéticos.** Nada institucional ni de personas reales.
- **Ninguna llave en el repositorio.** El `.env` ya está en `.gitignore`.
- **Herramientas gratuitas.** No hace falta (ni se pide) poner saldo en ninguna cuenta.
- **Se puede demostrar sin llave**: con `--simulado` (adapte `GUION_SIMULADO`) y con las pruebas.

### Opcional (hasta 10 puntos extra, sin pasar de 100)

- Una herramienta servida por un **servidor MCP** y conectada a OpenCode (sesión 4).
- Una herramienta de **recuperación de documentos** (RAG) sobre documentos de prueba, con una prueba de que recupera el documento correcto.
- Una **evaluación con el modelo real**: los cinco casos de su `HARNESS.md` ejecutados con un script que reporte cuántos pasan.
- Una historia o un agente más de lo pedido.
- Un video corto (2 a 3 minutos) con la demo, enlazado en el README.

## Cómo se evalúa

Se evalúa **lo que usted agregó** a la plantilla, no la plantilla.

| Criterio | Puntos | Qué se mira |
|---|---|---|
| Especificación | 20 | La historia dice quién, qué y para qué; la SPEC no tiene preguntas abiertas; cada criterio de aceptación tiene una prueba; un commit por tarea |
| Herramientas | 30 | Hacen una cosa, están bien descritas, sus errores se pueden leer, la de escritura pide aprobación y todas tienen pruebas |
| El equipo adaptado | 20 | Las herramientas están bien repartidas, las instrucciones son de su caso y el ADR justifica la decisión |
| Pruebas y CI | 10 | Pasan sin llave; el workflow está en verde en `entrega-final` |
| Documentos y uso responsable de la IA | 20 | README suficiente para ejecutarlo sin preguntar; `AGENTS.md` y `HARNESS.md` coherentes con el código; `USO_DE_IA.md` honesto y concreto, con una hoja de ruta de adopción; sin datos reales ni llaves |
| **Total** | **100** | Más hasta 10 puntos extra por lo opcional |

## Antes de entregar, revise

- [ ] `git clone` de su repositorio en otra carpeta, crear el entorno, `pip install -r requirements.txt` y `python -m pytest -q`: ¿pasa?
- [ ] ¿La demo con `--simulado` usa **sus** herramientas, no las de la biblioteca?
- [ ] `git log --oneline`: ¿se ve un commit por tarea del plan?
- [ ] ¿Hay alguna llave, `.env` o dato real en el historial? (`git log -p | grep -i key`)
- [ ] ¿La etiqueta `entrega-final` está en GitHub y el workflow está en verde?
