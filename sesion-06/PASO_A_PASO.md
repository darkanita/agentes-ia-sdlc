# Sesión 6 · Paso a paso del taller: adaptar la plantilla a su caso

Trabaje en **su repositorio del trabajo final** (por ejemplo `../mi-agente`), con el entorno del curso activado. Use OpenCode en el agente **Build** y lea cada cambio antes de aprobarlo.

## 0. Ponerse al día (5 min)

En la carpeta del curso:

```bash
git pull
```

**Si todavía no tiene su repositorio** (sesión 5, paso 8):

```bash
python proyecto-final/crear_proyecto.py ../mi-agente
```

**Si lo creó el jueves**, traiga la versión nueva de `tests/test_equipo.py` (ya no depende de las herramientas de la biblioteca, así que no se rompe cuando usted las reemplace):

```powershell
# PowerShell, desde la carpeta del curso
Copy-Item -Force proyecto-final\plantilla\tests\test_equipo.py ..\mi-agente\tests\test_equipo.py
```

```bash
# macOS / Linux
cp proyecto-final/plantilla/tests/test_equipo.py ../mi-agente/tests/test_equipo.py
```

Luego, en su repositorio: `python -m pytest -q` debe dar **16 passed**. Haga commit: `git commit -am "Actualiza las pruebas del equipo"`.

## 1. ¿Dónde estoy? (2 min)

Marque lo que ya tiene. Lo que falte es su plan para hoy.

- [ ] Repositorio en GitHub con la plantilla y el workflow `Pruebas` visible en Actions
- [ ] `specs/0001-<herramienta>/` con `HISTORIA.md`, `SPEC.md` **aprobada** y `PLAN.md`
- [ ] Datos de prueba de su caso en `datos/`
- [ ] Sus agentes en `AGENTES` y sus instrucciones en `instrucciones/`
- [ ] Primera herramienta implementada con sus pruebas, un commit por tarea

## 2. Sus datos de prueba (10 min)

```
Lee AGENTS.md, src/agente/herramientas.py y datos/biblioteca.json. Mi caso es: <describa su caso en dos líneas>. Crea datos/<nombre>.json con datos SINTÉTICOS para mi caso (entre 5 y 15 registros, con algún caso borde: un registro sin disponibilidad, un valor en cero o un estado poco común). No modifiques ningún otro archivo.
```

Revise el archivo: ¿son datos inventados? ¿Hay casos borde que le sirvan para las pruebas? En `herramientas.py`, cambie `DATOS` para que apunte a su archivo cuando reemplace las herramientas (paso 4).

## 3. Sus agentes (10 min)

Decida (y anote en `ADR.md`) qué agentes necesita. Lo más simple, y suficiente: **dos**, uno de consultas (solo lectura) y uno de acciones (escritura con aprobación).

```
Adapta el equipo a mi caso: <caso>. En src/agente/equipo.py cambia solo el diccionario AGENTES (nombres en minúscula, sin espacios, y una descripción de una línea para el supervisor). Crea o renombra en instrucciones/ un archivo .md por agente con su rol, reglas y formato (como los actuales), y adapta instrucciones/supervisor.md a mi caso. No cambies nada más.
```

Revise:

- `AGENTES` y `HERRAMIENTAS_POR_AGENTE` (en `herramientas.py`) deben tener **los mismos nombres**. La prueba `test_cada_agente_tiene_herramientas_reales` se lo recuerda.
- Hay un `instrucciones/<agente>.md` por cada agente (`test_cada_agente_tiene_instrucciones`).

## 4. La primera herramienta, desde su PLAN (35 min)

Si su SPEC ya está aprobada y tiene PLAN, implemente **tarea por tarea**:

```
/tarea specs/0001-<herramienta> T1
```

Si `/tarea` no sabe dónde poner el código, agregue esto al pedido: *"La herramienta va en src/agente/herramientas.py con @lectura o @escritura, sus pruebas en tests/test_herramientas.py y se asigna en HERRAMIENTAS_POR_AGENTE."*

Después de cada tarea:

```bash
python -m pytest -q
git add src tests specs
git commit -m "<mensaje que propuso el agente> (T1)"
```

Cuando su herramienta funcione, **quite las de la biblioteca** (y sus pruebas) de `herramientas.py`, `HERRAMIENTAS_POR_AGENTE` y `tests/test_herramientas.py`.

### Revise las pruebas que generó el agente

Las pruebas generadas parecen buenas aunque no prueben nada. Antes de aprobarlas:

- [ ] ¿Cada criterio de aceptación de la SPEC tiene una prueba?
- [ ] ¿Comprueban un **resultado** concreto (un valor, un mensaje, un archivo), o solo que "no falla"?
- [ ] ¿Hay al menos una prueba de **error** (dato que no existe, entrada inválida)?
- [ ] ¿La de escritura comprueba que **sí** escribe, y en una carpeta temporal (la fixture `salidas_temporales`)?
- [ ] ¿Usan datos de prueba, sin red ni llaves?
- [ ] Si borra la línea clave del código, ¿alguna prueba falla? (Pruébelo una vez y vuelva a ponerla.)

## 5. La demo sin llave con su caso (5 min)

En `src/agente/modelo.py`, ajuste `GUION_SIMULADO` (qué herramienta usa el agente simulado según las palabras de la petición) y `PALABRAS_DE_ACCION`:

```powershell
$env:PYTHONPATH="src"; python -m agente "<una petición de su caso>" --simulado
```

## 6. Subir y ver el CI (3 min)

```bash
python -m pytest -q
git push
```

En GitHub, pestaña **Actions**: el workflow `Pruebas` debe quedar en verde.

## Meta de hoy

Su caso en la plantilla y la **primera herramienta con SPEC, PLAN y pruebas**, en GitHub con el CI en verde. Lo que falte, antes del miércoles: [`autonomo/INSTRUCCIONES.md`](autonomo/INSTRUCCIONES.md).
