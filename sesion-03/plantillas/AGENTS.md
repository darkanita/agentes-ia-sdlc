# AGENTS.md

<!-- Instrucciones para el agente de código (OpenCode). Corto y concreto: el agente lo lee en cada sesión
     y cada línea cuesta tokens. Escriba solo lo que el agente no puede deducir leyendo el código. -->

## Qué es este proyecto
<!-- Una o dos líneas: qué hace y para quién. -->

## Cómo se ejecuta y cómo se prueba
<!-- Los comandos exactos. Ejemplo: -->
- Instalar: `python -m pip install -r requirements.txt`
- Pruebas: `python -m pytest -q`
- Ejecutar: `...`

## Reglas del negocio
<!-- Lo que el código debe respetar y que no se adivina. Ejemplo: "se aprueba con 3.0 o más, en escala de 0.0 a 5.0". -->
-

## Cómo trabajamos
- Antes de cambiar código, escribir una prueba que falle y mostrarla.
- Cambios pequeños: solo lo necesario para la tarea pedida.
- <!-- Estilo: idioma de nombres y docstrings, formato, librerías permitidas. -->

## Lo que NO se hace
- No leer ni modificar archivos `.env` ni credenciales.
- No usar ni crear datos reales: solo los datos sintéticos de `datos/`.
- No hacer `git push` ni cambiar la configuración del repositorio.
- <!-- Carpetas o archivos que no se tocan. -->
