# Trabajo final · Un agente para su caso, construido con agentes de código

**Individual.** Fecha límite: **jueves 17 de diciembre de 2026, 11:59 p. m.** Presentación: **viernes 18 de diciembre**, en clase.

Usted construye, para **el caso que eligió en la sesión 2**, un sistema de agentes pequeño en LangGraph, con su harness, su especificación y sus pruebas, usando OpenCode como agente de código. No se espera un producto grande: se espera un producto **pequeño, bien especificado, con controles y con pruebas**.

> Puede partir del código de las demos del curso (`sesion-03`, `sesion-04`), pero debe adaptarlo a su caso. Diga en el README de qué demo partió.

## Calendario

| Fecha | Sesión | Qué se ve | Qué debería tener listo al terminar el día |
|---|---|---|---|
| Jueves 10 dic | Hoy | Historia → SPEC → PLAN con OpenCode | Su `HARNESS.md` revisado y la historia de su primera herramienta |
| Lunes 14 dic | Clase | Sistema multiagente supervisado con LangGraph | Primera herramienta con SPEC, PLAN y pruebas (entregable 3) |
| Miércoles 16 dic | Clase | Evaluación, pruebas en GitHub Actions y seguridad | Agente funcionando (entregable 4) |
| **Jueves 17 dic, 11:59 p. m.** | — | **Entrega** | Todo lo de la lista de abajo |
| Viernes 18 dic | Clase | **Presentaciones** y hoja de ruta de adopción | — |

## Qué entrega

Un repositorio en GitHub (público, o privado con acceso para `darkanita`) con una etiqueta `entrega-final` en el commit que se evalúa:

```bash
git tag entrega-final
git push origin entrega-final
```

Envíe el enlace por el canal del curso antes de la fecha límite. Lo que se suba después de la etiqueta no se evalúa.

### Lo obligatorio

| # | Entregable | Visto en | Qué debe tener |
|---|---|---|---|
| 1 | `README.md` | — | El caso en un párrafo (quién lo usa y para qué), cómo instalarlo y ejecutarlo, un ejemplo de ejecución y de qué demo partió |
| 2 | `AGENTS.md` | Sesión 3 | Las instrucciones para el agente de código: comandos, reglas, lo que no se toca, cuándo preguntar |
| 3 | `specs/` | Sesión 5 | Al menos **una** historia con `HISTORIA.md`, `SPEC.md` aprobada (sin preguntas abiertas) y `PLAN.md`, implementada tarea por tarea: **un commit por tarea** |
| 4 | El agente en LangGraph | Sesiones 3 y 4 | Un archivo de instrucciones · al menos **dos herramientas** propias con buenas descripciones · al menos **una de escritura con aprobación humana** (`interrupt`) · errores que vuelven como observación · un límite de pasos |
| 5 | Multiagente | Sesiones 4 y 6 | Al menos **dos agentes** coordinados (supervisor, router o jerárquica) y un `ADR.md` de 5 a 10 líneas: contexto, opciones, decisión y consecuencias |
| 6 | `HARNESS.md` | Sesión 4 | Actualizado con lo que construyó: herramientas, permisos, aprobación, límites, datos y los cinco casos |
| 7 | Pruebas | Sesiones 2 a 7 | `python -m pytest -q` pasa **sin llave ni red**: pruebas de cada herramienta y al menos una del grafo con un LLM falso (como en los laboratorios 2 y 3) |
| 8 | GitHub Actions | Sesión 7 | Un workflow que corre las pruebas en cada push, en verde en el commit `entrega-final` |
| 9 | `USO_DE_IA.md` | Todas | Cómo usó OpenCode: tres prompts o comandos que le sirvieron, un cambio que **rechazó** y por qué, y un error del agente que usted detectó |

### Las reglas que no se negocian

- **Solo datos de prueba o sintéticos.** Nada institucional ni de personas reales.
- **Ninguna llave en el repositorio.** `.env` en `.gitignore`; un `.env.ejemplo` sin valores.
- **Herramientas gratuitas.** No hace falta (ni se pide) poner saldo en ninguna cuenta.
- El agente debe poder demostrarse **sin llave**: con un modo simulado o con las pruebas del punto 7.

### Opcional (suma hasta 10 puntos extra, sin pasar de 100)

- Una herramienta servida por un **servidor MCP** y conectada a OpenCode (sesión 4).
- Una herramienta de **recuperación de documentos** (RAG) sobre documentos de prueba, con al menos una prueba de que recupera el documento correcto.
- Una **evaluación con el modelo real**: los cinco casos de su `HARNESS.md` ejecutados con un script que reporte cuántos pasan.
- Una segunda historia completa en `specs/`.

## La presentación (viernes 18)

**Cinco minutos por persona**, con la demo en vivo o grabada:

1. El caso y quién lo usaría (30 s).
2. La demo: una consulta que funciona, una que el agente **rechaza o pregunta**, y una acción que **pide aprobación** (2 min).
3. Una decisión de diseño: su ADR o su harness (1 min).
4. **Hoja de ruta de adopción** (1 min 30 s): si su equipo adoptara agentes de código y agentes producto, ¿por dónde empezaría, qué controles pondría y qué no automatizaría todavía?

## Cómo se evalúa

| Criterio | Puntos | Qué se mira |
|---|---|---|
| Especificación | 15 | La historia dice quién, qué y para qué; la SPEC no tiene preguntas abiertas; cada criterio de aceptación tiene una prueba; un commit por tarea |
| Harness | 15 | `AGENTS.md`, instrucciones y `HARNESS.md` coherentes con el código; los permisos y la aprobación son **controles**, no solo peticiones en el prompt |
| El agente funciona | 20 | Las herramientas hacen una cosa y están bien descritas; los errores vuelven como observación; hay límite de pasos; la aprobación humana funciona (aprobar y rechazar) |
| Multiagente | 15 | Cada agente tiene una responsabilidad clara; la coordinación funciona; el ADR justifica la arquitectura |
| Pruebas y CI | 15 | Las pruebas pasan sin llave; cubren herramientas y grafo; el workflow está en verde |
| Uso responsable de la IA | 10 | `USO_DE_IA.md` honesto y concreto; sin datos reales ni llaves; se ve criterio propio sobre lo que propuso el agente |
| Presentación | 10 | Demo clara en 5 minutos; la hoja de ruta es concreta |
| **Total** | **100** | Más hasta 10 puntos extra por lo opcional |

## Antes de entregar, revise

- [ ] `git clone` de su repositorio en otra carpeta, crear el entorno, `pip install -r requirements.txt` y `python -m pytest -q`: ¿pasa?
- [ ] ¿El README alcanza para que otra persona lo ejecute sin preguntarle nada?
- [ ] `git log --oneline`: ¿se ve un commit por tarea del plan?
- [ ] ¿Hay alguna llave, `.env` o dato real en el historial? (`git log -p | grep -i key`)
- [ ] ¿La etiqueta `entrega-final` está en GitHub y el workflow está en verde?
