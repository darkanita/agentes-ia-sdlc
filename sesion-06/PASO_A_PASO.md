# Sesión 6 · Paso a paso del taller: adaptar la plantilla a su caso

Trabaje en **su repositorio del trabajo final** (por ejemplo `../mi-agente`), con el entorno del curso activado. Use OpenCode en el agente **Build** y lea cada cambio antes de aprobarlo.

> **Demo de multiagente con RAG (la de la clase):** su paso a paso está en [`multiagente-rag/README.md`](multiagente-rag/README.md#paso-a-paso-para-ejecutar-la-demo).

## 0. Elegir el caso y crear el repositorio (10 min)

En la carpeta del curso:

```bash
git pull
python proyecto-final/crear_proyecto.py --casos
```

Lea los `CASO.md` del [banco de casos](../proyecto-final/casos/README.md) y elija uno. También puede traer **su propio caso** o **su propia plantilla** (opciones B y C de [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md#tres-maneras-de-hacerlo)); escriba en el canal su opción y su caso. Luego (opciones A y B):

```bash
python proyecto-final/crear_proyecto.py ../mi-agente --caso <caso>
cd ../mi-agente
python -m pip install -r requirements.txt
python -m pytest -q                           # 16 passed
```

**Caso propio (B):** el mismo comando sin `--caso`; luego copie `proyecto-final/casos/PLANTILLA_CASO.md` a `../mi-agente/CASO.md`, llénelo y cree sus datos inventados en `datos/`.

**Plantilla propia (C):** abra su repositorio y revise la lista de lo mínimo de `TRABAJO_FINAL.md`. Desde el paso 2 (historia y SPEC) el taller es igual para todos.

**Si ya había creado `../mi-agente` el jueves:** ejecute el mismo comando con `--caso` (solo agrega `CASO.md` y los datos) y traiga la versión nueva de las pruebas del equipo, que ya no dependen de la biblioteca:

```powershell
# PowerShell, desde la carpeta del curso
Copy-Item -Force proyecto-final\plantilla\tests\test_equipo.py ..\mi-agente\tests\test_equipo.py
```

```bash
# macOS / Linux
cp proyecto-final/plantilla/tests/test_equipo.py ../mi-agente/tests/test_equipo.py
```

Súbalo a GitHub (repositorio vacío en github.com → "push an existing repository") y haga commit de lo que agregó.

## 1. ¿Dónde estoy? (2 min)

Marque lo que ya tiene. Lo que falte es su plan para hoy.

- [ ] Caso elegido y su `CASO.md` en el repositorio
- [ ] Repositorio en GitHub con la plantilla
- [ ] `specs/0001-<herramienta>/` con `HISTORIA.md`, `SPEC.md` **aprobada** y `PLAN.md` (la historia de `CASO.md` es un buen comienzo)
- [ ] `DATOS` en `herramientas.py` apunta a los datos de su caso
- [ ] Sus agentes en `AGENTES` y sus instrucciones en `instrucciones/`
- [ ] Primera herramienta implementada con sus pruebas, un commit por tarea

## 2. Su historia y su SPEC (15 min)

Use la historia que trae su `CASO.md` como punto de partida:

```bash
mkdir -p specs/0001-<herramienta>
```

Escriba `specs/0001-<herramienta>/HISTORIA.md` con la plantilla `specs/_plantillas/HISTORIA.md` (quién, qué, para qué y 2 o 3 criterios de aceptación). Después, en OpenCode (Build):

```
/spec specs/0001-<herramienta>
```

La persona de al lado hace de "cliente" y responde sus preguntas abiertas; usted actualiza la SPEC y la deja **aprobada**. Luego:

```
/plan specs/0001-<herramienta>
```

Los datos de su caso ya están en `datos/` (vienen con `--caso`). Si necesita más registros o un caso borde, pídaselos a OpenCode: *"Agrega a datos/<archivo>.json tres registros inventados más, incluido uno con <caso borde>. No modifiques otros archivos."*

## 3. Sus agentes (10 min)

Decida (y anote en `ADR.md`) qué agentes necesita. Lo más simple, y suficiente: **dos**, uno de consultas (solo lectura) y uno de acciones (escritura con aprobación).

```
Adapta el equipo a mi caso: <caso>. En src/agente/equipo.py cambia solo el diccionario AGENTES (nombres en minúscula, sin espacios, y una descripción de una línea para el supervisor). Crea o renombra en instrucciones/ un archivo .md por agente con su rol, reglas y formato (como los actuales), y adapta instrucciones/supervisor.md a mi caso. No cambies nada más.
```

Revise:

- `AGENTES` y `HERRAMIENTAS_POR_AGENTE` (en `herramientas.py`) deben tener **los mismos nombres**. La prueba `test_cada_agente_tiene_herramientas_reales` se lo recuerda.
- Hay un `instrucciones/<agente>.md` por cada agente (`test_cada_agente_tiene_instrucciones`).

## 4. La primera herramienta, desde su PLAN (30 min)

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

## 6. Pruebas en verde y subir (3 min)

```bash
python -m pytest -q
git push
```

Las pruebas deben pasar en su computador antes de cada `git push`. No se usa GitHub Actions.

## Meta de hoy

Caso elegido, repositorio en GitHub, **SPEC aprobada y PLAN** de su primera herramienta, y esa herramienta empezada con `/tarea`. Lo que falte, antes del miércoles: [`autonomo/INSTRUCCIONES.md`](autonomo/INSTRUCCIONES.md).
