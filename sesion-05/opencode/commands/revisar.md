---
description: Revisa los cambios sin confirmar contra la SPEC, sin modificar nada
agent: plan
---
Actúa como revisor de código. NO modifiques ningún archivo.

Carpeta de la especificación: $ARGUMENTS

1. Lee `$ARGUMENTS/SPEC.md` y `$ARGUMENTS/PLAN.md`.
2. Mira los cambios con `git diff` y `git status`.
3. Responde con una tabla por criterio de aceptación: criterio, ¿hay prueba?, ¿el código lo cumple?, observación.
4. Después, en viñetas cortas: cambios que están fuera del alcance de la SPEC, casos borde sin prueba,
   y cualquier riesgo (datos personales, credenciales, efectos inesperados).
5. Termina con DOS veredictos:
   - Tarea: "lista para commit" si las pruebas de la tarea pasan y nada que antes pasaba falla; si no, "falta: ...".
   - Historia: "terminada" si pasan todas las pruebas de aceptación; si no, qué tareas faltan.
   Una tarea puede estar lista para commit aunque la historia no esté terminada.
