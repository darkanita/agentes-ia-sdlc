---
description: Convierte una historia de usuario en una especificación (SPEC.md), sin escribir código
agent: build
---
Actúa como analista funcional del equipo. Vas a convertir una historia de usuario en una especificación.
NO escribas ni modifiques código, pruebas ni datos.

Carpeta de la historia: $ARGUMENTS

1. Lee `$ARGUMENTS/HISTORIA.md`, `AGENTS.md` (si existe) y el código relacionado en `src/` y `tests/`.
2. Escribe `$ARGUMENTS/SPEC.md` siguiendo la estructura de `specs/_plantillas/SPEC.md`.
   - En "Comportamiento esperado" e "Interfaz", propón lo que puedas deducir del código existente,
     reutilizando las funciones que ya existen en lugar de duplicarlas.
   - En "Preguntas abiertas" lista TODO lo que la historia no deja claro: umbrales, casos borde,
     ordenamientos, formatos de salida, errores, nombres. No lo decidas tú: pregúntalo.
   - Deja el estado en "borrador".
3. Solo puedes crear o editar archivos dentro de `$ARGUMENTS`.
4. Al terminar, muéstrame la lista de preguntas abiertas, numeradas, y nada más.
