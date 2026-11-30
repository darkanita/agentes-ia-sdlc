# AGENTS.md

<!--
PLANTILLA. Instrucciones para el agente de código (OpenCode u otro). Cómo usarla:
- Llene cada sección y borre estos comentarios y las secciones que no apliquen.
- El agente lee este archivo completo al empezar cada sesión: cada línea cuesta tokens.
  Escriba solo lo que el agente NO puede deducir leyendo el código. Apunte a 40-80 líneas.
- Use comandos exactos (que se puedan copiar y pegar) y reglas verificables
  ("se aprueba con 3.0 o más"), no deseos vagos ("escribir buen código").
- Es un archivo vivo: cada vez que el agente se equivoque en algo repetible, agregue la regla aquí.
Ejemplo completo: AGENTS.ejemplo.md (para practica-indicadores).
-->

## Qué es este proyecto
<!-- 2-3 líneas: qué hace, para quién y en qué estado está (prototipo, en producción...). -->
<!-- Ej.: Calcula indicadores académicos para la oficina de planeación. Datos sintéticos. -->

## Estructura
<!-- Solo las carpetas y archivos importantes, con una frase cada uno. -->
- `src/<paquete>/` — <!-- código --> 
- `tests/` — <!-- pruebas -->
- `datos/` — <!-- datos y cómo se generan -->

## Comandos
<!-- Exactos. Si el equipo usa Windows y Linux/macOS, ponga las dos variantes cuando cambien. -->
- Preparar el entorno: `python -m venv .venv` y activarlo; luego `python -m pip install -r requirements.txt`
- Todas las pruebas: `python -m pytest -q`
- Una sola prueba: `python -m pytest -q tests/<archivo>.py::<nombre_prueba>`
- Ejecutar: `...`
- Revisar estilo (si existe): `...`

## Reglas del negocio
<!-- Lo que el código debe respetar y que no se adivina leyendo el código.
     Definiciones, umbrales, unidades, redondeos, casos borde. -->
-
-

## Datos
<!-- Qué archivos hay, sus columnas importantes, los valores posibles y de dónde salen. -->
-

## Convenciones de código
<!-- Idioma de nombres y docstrings, tipado, estilo, librerías permitidas. -->
- Nombres, docstrings y mensajes de error en <!-- español / inglés -->.
- <!-- Ej.: anotaciones de tipo en funciones públicas. -->
- No agregar dependencias nuevas sin preguntar.

## Cómo trabajamos
- Para tareas de más de un archivo, proponer primero un plan corto y esperar aprobación.
- Corregir un error: primero una prueba que lo reproduzca y falle; mostrarla; después el arreglo.
- Cambios pequeños: solo lo necesario para la tarea; no reformatear ni "mejorar" código ajeno a ella.
- Al terminar, correr todas las pruebas y mostrar el resultado.

## Git
- Commits pequeños con mensaje en <!-- español -->, en imperativo: "Corrige ...", "Agrega ...".
- No hacer `git push`, no cambiar de rama ni reescribir el historial sin que se pida.

## Lo que NO se hace
- No leer, mostrar ni modificar `.env` ni otras credenciales.
- No usar ni crear datos reales de personas: solo datos sintéticos.
- No desactivar, borrar ni debilitar pruebas para que pasen.
- <!-- Carpetas o archivos que no se tocan. -->

## Cuándo preguntar
<!-- Situaciones en las que el agente debe detenerse y preguntar en vez de suponer. -->
- Si una regla del negocio no está clara o el pedido contradice este archivo.
- Antes de borrar archivos o cambiar algo fuera del alcance pedido.

## Terminado significa
- Las pruebas pasan (`python -m pytest -q`).
- Hay una prueba para el cambio.
- Se explicó en 2-3 líneas qué cambió y por qué.
