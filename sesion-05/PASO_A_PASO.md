# Sesión 5 · Paso a paso

Trabajamos en **su** `practica-indicadores` (la de la sesión 2). En los comandos se supone que está al lado de la carpeta del curso; si no, cambie `../practica-indicadores` por su ruta.

## 0. Entorno al día

En la carpeta del curso, con el entorno activado:

```bash
git pull
cd ../practica-indicadores
git status                    # debe decir "nothing to commit" (si no, haga commit o git stash)
python -m pytest -q           # todo en verde antes de empezar
git switch -c feature/0001-alertas
cd ../agentes-ia-sdlc
```

> Trabajar en una **rama** es parte del flujo: si algo sale mal, `main` queda intacta.

## 1. Preparar el repositorio y leer la historia (5 min)

```bash
python sesion-05/preparar_practica.py ../practica-indicadores --historia
```

Esto copia a `practica-indicadores`:

- `.opencode/commands/`: los comandos `/spec`, `/plan`, `/tarea` y `/revisar`. Ábralos: son prompts.
- `specs/_plantillas/`: las plantillas.
- `specs/0001-alertas/HISTORIA.md`: la historia de hoy.

Lea la historia. **Antes de seguir, escriba en un papel tres cosas que la historia no deja claras.**

## 2. De la historia a la SPEC (10 min)

Abra OpenCode **en `practica-indicadores`** (con el entorno del curso activado) y en el agente **Build** escriba:

```
/spec specs/0001-alertas
```

Apruebe solo la creación de `specs/0001-alertas/SPEC.md` (si propone tocar otra cosa, recházelo). Al final le mostrará las **preguntas abiertas**.

- Compare con sus tres dudas del paso 1: ¿encontró las mismas? ¿Más?
- Abra `SPEC.md`: ¿reutiliza `tasa_aprobacion` o propone calcularla de nuevo?
- ¿Decidió algo que debió preguntar? (Pista: busque "65" y "menor".)

## 3. La coordinadora responde (10 min)

Ahora sí, abra [`historia/RESPUESTAS.md`](historia/RESPUESTAS.md). En OpenCode:

```
Estas son las respuestas de la coordinadora a las preguntas abiertas: <pegue la tabla de RESPUESTAS.md>. Actualiza specs/0001-alertas/SPEC.md con estas decisiones: llena las secciones 3, 4 y 5, marca cada pregunta como respondida y deja el estado en "aprobada". No toques ningún otro archivo.
```

Lea la SPEC actualizada **completa**. Usted la está aprobando: si algo no coincide con las respuestas, corríjalo (a mano o con otro prompt).

> El caso que más importa: con los datos del proyecto, **Química General tiene exactamente 60 %** en 2026-1. ¿Está en alerta con umbral 0.6? La respuesta está en la SPEC, no en la cabeza del agente.

## 4. De la SPEC al PLAN (8 min)

```
/plan specs/0001-alertas
```

Revise la tabla de tareas:

- ¿Son pequeñas? ¿Cada una tiene su prueba?
- ¿Cada criterio de aceptación (CA1, CA2, CA3) queda cubierto?
- ¿La lógica va antes que la terminal?

Si quiere comprobar el control: cambie el estado de la SPEC a "borrador", ejecute `/plan` otra vez (debe negarse) y vuelva a dejarla "aprobada".

## 5. Las pruebas de aceptación (5 min)

La coordinadora y el equipo acordaron estas pruebas: son la definición de "terminado".

```bash
# desde la carpeta del curso
python sesion-05/preparar_practica.py ../practica-indicadores --pruebas
cd ../practica-indicadores
python -m pytest -q tests/test_alertas.py        # en rojo: la función todavía no existe
```

Abra `tests/test_alertas.py` y relacione cada prueba con un criterio (CA1, CA2, CA3) y con una respuesta de la coordinadora.

> **Las pruebas de aceptación son la definición de terminado de la HISTORIA, no de cada tarea.** Van a estar en rojo hasta la última tarea, y eso es lo esperado. Por eso:
> - Haga ahora un primer commit solo con la especificación: `git add specs .opencode` y `git commit -m "Agrega historia, SPEC y PLAN 0001"`.
> - En cada tarea, el commit lleva el código y las pruebas **de esa tarea**. Una tarea está lista cuando sus pruebas pasan y nada que antes pasaba se rompe.
> - `tests/test_alertas.py` se sube con la **última** tarea, cuando todo pasa. (En un repositorio con CI, la alternativa es subirlo marcado con `@pytest.mark.xfail` y quitar la marca al final.)

## 6. Tarea por tarea, la prueba primero (12 min)

```
/tarea specs/0001-alertas T1
```

Siga lo que hace y **lea cada cambio antes de aprobarlo**:

1. ¿Escribió primero la prueba y le mostró que falla?
2. ¿El código es el mínimo para esa tarea, o se adelantó a otras?
3. ¿Corrió **todas** las pruebas al final?

Cuando termine, haga usted el commit (el agente solo lo propone), **sin** las pruebas de aceptación todavía:

```bash
git add src tests specs
git reset tests/test_alertas.py
git commit -m "<el mensaje que propuso, si le parece bien>"
```

## 7. Revisar contra la SPEC (5 min)

Con la siguiente tarea hecha (o al final), antes del commit:

```
/revisar specs/0001-alertas
```

Use el agente **Plan** (no cambia nada). Lea la tabla por criterio y el veredicto. Termine las tareas que falten en casa: cuando `python -m pytest -q` pase completo, incluidas las 12 pruebas de `test_alertas.py`, la historia está terminada.

```bash
cd src && python -m indicadores alertas 2026-1 && python -m indicadores alertas 2026-1 --umbral 0.6
```

```powershell
# PowerShell, en practica-indicadores
$env:PYTHONPATH="src"; python -m indicadores alertas 2026-1; python -m indicadores alertas 2026-1 --umbral 0.6
```

## 8. Taller: su trabajo final (35 min)

Lea primero [`TRABAJO_FINAL.md`](../TRABAJO_FINAL.md). Individual o en pareja.

1. **Su repositorio con la plantilla** (10 min), desde la carpeta del curso:

   ```bash
   python proyecto-final/crear_proyecto.py ../mi-agente
   cd ../mi-agente
   python -m pip install -r requirements.txt
   python -m pytest -q
   ```

   Pruebe la demo sin llave y súbalo a GitHub: [`proyecto-final/README.md`](../proyecto-final/README.md). Si ya tenía un repositorio para su caso, use su ruta: el script solo agrega lo que falte.

2. **Su primera herramienta** (25 min): elija **una** de la tabla de herramientas de su `HARNESS.md` y, en su repositorio, con OpenCode:
   - Escriba `specs/0001-<herramienta>/HISTORIA.md` con la plantilla `specs/_plantillas/HISTORIA.md`: quién la necesita, qué hace, para qué, y 2 o 3 criterios de aceptación.
   - `/spec specs/0001-<herramienta>`. Pídale a la persona de al lado que haga de "cliente" y responda sus preguntas abiertas (usted hace lo mismo por ella). Usted actualiza y aprueba su SPEC.
   - `/plan specs/0001-<herramienta>`.

La implementación (`/tarea`, una tarea a la vez) es para el lunes 14: [`autonomo/INSTRUCCIONES.md`](autonomo/INSTRUCCIONES.md).
