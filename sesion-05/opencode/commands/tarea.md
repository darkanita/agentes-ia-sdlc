---
description: Implementa UNA tarea del PLAN.md con la prueba primero. Uso - /tarea specs/0001-alertas T1
agent: build
---
Vas a implementar SOLO la tarea $2 del plan `$1/PLAN.md`, que viene de la especificación `$1/SPEC.md`.

1. Lee la SPEC, el PLAN y `AGENTS.md`. Si la tarea $2 no existe o ya está hecha, detente y dímelo.
2. Primero la prueba: escribe en `tests/` la prueba que indica el plan para $2. Ejecútala con
   `python -m pytest -q` y muéstrame que FALLA, y por qué falla.
3. Después el código: el cambio mínimo para que esa prueba pase. No hagas nada de otras tareas.
4. Ejecuta `python -m pytest -q` completo y muéstrame el resultado. Todas las pruebas deben pasar, salvo las
   pruebas de aceptación de tareas que en el PLAN siguen pendientes: dime cuáles fallan y a qué tarea corresponden.
   Nada que antes pasaba puede fallar ahora.
5. En `$1/PLAN.md`, cambia el estado de $2 a "hecha".
6. Propón un mensaje de commit en español e imperativo que mencione $2. NO hagas el commit.
