# Trabajo autónomo · antes de la sesión 6 (lunes 14 de diciembre)

Tiempo estimado: 3 horas. Lo más importante es la sección 2.

## 1. (Opcional) Terminar la historia "Asignaturas en alerta"

En `practica-indicadores`, rama `feature/0001-alertas`:

1. Las tareas que falten del `PLAN.md`, una por una, con `/tarea specs/0001-alertas T2`, etc. Un commit por tarea.
2. `/revisar specs/0001-alertas` antes del último commit.
3. `python -m pytest -q` completo en verde, incluidas las 12 pruebas de `tests/test_alertas.py`.
4. Integre la rama: `git switch main` y `git merge feature/0001-alertas`. (Si su repositorio está en GitHub, mejor: suba la rama y abra un pull request con la historia en la descripción.)

## 2. La primera herramienta de su agente (trabajo final)

En el repositorio de su trabajo final (creado con la plantilla), con lo que empezó en clase:

1. `specs/0001-<herramienta>/` con `HISTORIA.md`, `SPEC.md` aprobada y `PLAN.md`.
2. La herramienta implementada **tarea por tarea** con `/tarea` en `src/agente/herramientas.py`, con `@lectura` o `@escritura` y sus pruebas en `tests/`, sobre datos de prueba. Un commit por tarea.
3. Un `ADR.md` breve: qué arquitectura usará su agente (router, supervisor o jerárquica) y por qué. Use el ejercicio del notebook `sesion-04/complementos/sucursal_bancaria_multiagente.ipynb`.

Preguntas para revisar su trabajo:

- ¿Las preguntas abiertas las respondió una persona, o el agente las "resolvió" solo?
- ¿Cada criterio de aceptación tiene una prueba?
- ¿Alguna tarea quedó tan grande que el agente cambió muchos archivos a la vez? Divídala.
- ¿Su `AGENTS.md` necesita una regla nueva después de lo que vio hacer al agente?

Lea el enunciado completo del trabajo final: [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md). Fecha límite: **jueves 17 de diciembre, 11:59 p. m.**

## 3. Leer (20 min)

La documentación de comandos de OpenCode (`opencode.ai/docs/commands`) y la página principal de GitHub Spec Kit (`github.github.com/spec-kit`). Anote un comando que le gustaría agregar a su equipo.

Recuerde: **solo datos de prueba**, nunca información institucional.
