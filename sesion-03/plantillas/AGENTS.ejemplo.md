# AGENTS.md

## Qué es este proyecto
Paquete de Python que calcula indicadores académicos (tasa de aprobación, promedio ponderado y
tasa de deserción por cohorte) para la oficina de planeación. Prototipo con datos sintéticos.

## Estructura
- `src/indicadores/calculos.py` — los indicadores. Casi todo cambio de lógica va aquí.
- `src/indicadores/datos.py` — carga de los CSV en las clases `Calificacion` y `Matricula`.
- `src/indicadores/__main__.py` — CLI mínima (`python -m indicadores ...`).
- `tests/` — pruebas con pytest. Usan datos pequeños armados en la prueba, no los CSV.
- `datos/` — CSV sintéticos generados por `datos/generar_datos.py` (semilla fija).

## Comandos
- Preparar el entorno: `python -m venv .venv`, activarlo y `python -m pip install pytest`
- Todas las pruebas: `python -m pytest -q`
- Una sola prueba: `python -m pytest -q tests/test_calculos.py::test_tasa_aprobacion`
- CLI en Linux/macOS: `PYTHONPATH=src python -m indicadores aprobacion "Cálculo I" 2026-1`
- CLI en PowerShell: `$env:PYTHONPATH="src"; python -m indicadores aprobacion "Cálculo I" 2026-1`
- Otros indicadores: `desercion "Ingeniería de Sistemas" 2021-1 2026-1` y `promedio E10001`

## Reglas del negocio
- Las notas van de 0.0 a 5.0. Una asignatura se aprueba con nota final de 3.0 **o más**.
- Tasa de aprobación: aprobados / estudiantes con nota en esa asignatura y periodo (y programa, si se indica).
- Promedio ponderado: suma de nota × créditos dividida por la suma de créditos.
- Tasa de deserción de una cohorte en un periodo: estudiantes de la cohorte que no están
  matriculados en ese periodo y **no se han graduado**. Los graduados no son desertores.
- Las tasas se devuelven como proporción de 0 a 1 con 4 decimales; el promedio, con 2 decimales.
  El formato de porcentaje solo se aplica en la CLI.
- Si no hay datos para lo pedido, se lanza `ValueError` con un mensaje claro; nunca se devuelve 0.

## Datos
- `calificaciones.csv`: periodo, programa, asignatura, codigo_estudiante, creditos, nota_final.
- `matriculas.csv`: codigo_estudiante, programa, cohorte, periodo, estado
  (`matriculado` | `retirado` | `graduado`).
- Periodos con formato `AAAA-S` (2025-2, 2026-1). La cohorte es el periodo de ingreso.
- Programas: Ingeniería de Sistemas, Ingeniería Industrial, Administración Ambiental.
- Los CSV no se editan a mano: si hace falta cambiarlos, se cambia el generador y se vuelve a correr.

## Convenciones de código
- Nombres, docstrings y mensajes de error en español.
- Anotaciones de tipo en todas las funciones públicas; docstring de una línea que diga qué devuelve.
- Solo librería estándar en `src/`. No agregar dependencias nuevas sin preguntar.

## Cómo trabajamos
- Para tareas de más de un archivo, proponer primero un plan corto y esperar aprobación.
- Corregir un error: primero una prueba en `tests/test_calculos.py` que lo reproduzca y falle;
  mostrar que falla; después el arreglo mínimo en `calculos.py`.
- Los casos borde se prueban siempre (por ejemplo, una nota de exactamente 3.0).
- Cambios pequeños: solo lo pedido; no reformatear ni renombrar código ajeno a la tarea.
- Al terminar, correr `python -m pytest -q` y mostrar el resultado.

## Git
- Commits pequeños, en español e imperativo: "Corrige la deserción con graduados".
- No hacer `git push`, no cambiar de rama ni reescribir el historial sin que se pida.

## Lo que NO se hace
- No leer, mostrar ni modificar `.env` ni otras credenciales.
- No usar ni crear datos reales de estudiantes: solo los sintéticos de `datos/`.
- No editar los CSV de `datos/` a mano.
- No desactivar, borrar ni debilitar pruebas para que pasen.

## Cuándo preguntar
- Si una regla del negocio no está en este archivo o el pedido la contradice.
- Si el cambio obliga a cambiar la firma de una función pública o el formato de los CSV.

## Terminado significa
- `python -m pytest -q` pasa completo.
- Hay al menos una prueba nueva que cubre el cambio.
- Se explicó en 2-3 líneas qué cambió y por qué.
