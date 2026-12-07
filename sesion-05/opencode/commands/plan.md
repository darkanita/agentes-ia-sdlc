---
description: Convierte una SPEC aprobada en un plan de tareas pequeñas (PLAN.md), sin escribir código
agent: build
---
Actúa como líder técnico del equipo. Vas a convertir una especificación aprobada en un plan.
NO escribas ni modifiques código, pruebas ni datos.

Carpeta: $ARGUMENTS

1. Lee `$ARGUMENTS/SPEC.md`. Si su estado no es "aprobada" o tiene preguntas abiertas sin respuesta,
   DETENTE y dime cuáles faltan. No inventes respuestas.
2. Lee el código relacionado en `src/` y `tests/`.
3. Escribe `$ARGUMENTS/PLAN.md` siguiendo `specs/_plantillas/PLAN.md`:
   - Máximo 5 tareas, en orden, cada una pequeña y con la prueba que la verifica.
   - Cada criterio de aceptación de la SPEC debe quedar cubierto por la prueba de alguna tarea.
   - La lógica va antes que la interfaz de la terminal.
4. Solo puedes crear o editar archivos dentro de `$ARGUMENTS`.
5. Al terminar, muéstrame la lista de tareas en una tabla (tarea, qué, prueba) y nada más.
