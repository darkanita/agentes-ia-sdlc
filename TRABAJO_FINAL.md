# Trabajo final

**Entrega: jueves 17 de diciembre de 2026, 11:59 p. m.** Individual o en pareja. Sin presentación: se evalúa el repositorio.

## En una frase

**Elija un caso del [banco de casos](proyecto-final/casos/README.md) y convierta el agente de ejemplo (una biblioteca) en un agente para ese caso, usando OpenCode.**

También puede traer **su propio caso** o **su propia plantilla**: vea [Tres maneras de hacerlo](#tres-maneras-de-hacerlo).

El agente de ejemplo ya funciona: tiene un supervisor, un agente que consulta, un agente que hace cambios y **pide permiso antes de hacerlos** y pruebas. Usted cambia lo que es de la biblioteca por lo de su caso.

## Un ejemplo: la mesa de ayuda de TI

Es el ejemplo que se muestra resuelto en clase (sesión 6), así que **elija otro caso** para su trabajo.

Hoy el agente de ejemplo hace esto:

> "Busca Cien años de soledad y resérvalo para U001" → busca el libro → **⏸ ¿Aprueba la reserva?** → sí → reserva.

Al terminar, su agente hace esto (con su caso):

> "¿Cómo va el ticket T-102?" → responde el estado.
> "Crea un ticket para U04: el monitor parpadea" → **⏸ ¿Aprueba?** → sí → lo crea.

Para llegar ahí:

| Paso | Qué hace | Visto en |
|---|---|---|
| 1 | **Crear el repositorio con su caso:** `python proyecto-final/crear_proyecto.py ../mi-agente --caso mesa-ayuda` | Sesión 6 |
| 2 | **Escribir qué quiere antes de programar:** una historia ("Como técnico de soporte, quiero crear un ticket…"), y con `/spec` y `/plan` de OpenCode, su especificación y su plan | Sesión 5 |
| 3 | **Programar dos herramientas de su caso** con `/tarea`, cada una con sus pruebas: una que consulta (`consultar_ticket`) y una que escribe y pide permiso (`crear_ticket`) | Sesiones 4 a 6 |
| 4 | **Ajustar el resto:** a qué agente va cada herramienta, las instrucciones de los agentes y la demo sin llave | Sesión 6 |
| 5 | **Pruebas en verde** en su computador (`python -m pytest -q`) | Sesión 7 |
| 6 | **Cuatro documentos cortos:** `README.md` (qué hace y cómo se ejecuta), `ADR.md` (por qué repartió así las herramientas), `USO_DE_IA.md` (cómo usó OpenCode, qué le corrigió y su hoja de ruta de adopción) y `HARNESS.md` (los controles de su agente) | Sesión 8 |

**En pareja:** dos historias (una por persona) y tres herramientas.

## Tres maneras de hacerlo

| | Caso | Base | Para quién |
|---|---|---|---|
| **A** (recomendada) | Uno del banco | La plantilla del curso | La mayoría: es la ruta que seguimos en clase |
| **B** | Uno propio | La plantilla del curso | Quien tiene una idea de su trabajo o de su interés |
| **C** | Uno propio o del banco | Su propia plantilla o proyecto | Quien ya tiene un agente o prefiere armar su estructura |

**B · Caso propio:** cree el repositorio sin `--caso` (`python proyecto-final/crear_proyecto.py ../mi-agente`), copie [`PLANTILLA_CASO.md`](proyecto-final/casos/PLANTILLA_CASO.md) como `CASO.md`, llénelo y ponga sus datos **inventados** en `datos/`. Lo demás es igual que en la opción A.

**C · Plantilla propia:** puede usar su estructura, en Python, y LangGraph u otro framework, siempre que su repositorio cumpla **lo mínimo**:

- [ ] Al menos **dos agentes** coordinados (supervisor, router u otra forma), con el ADR que explica por qué.
- [ ] Al menos **una herramienta de lectura** y **una de escritura**; la de escritura **pide aprobación humana** antes de ejecutarse.
- [ ] **Pruebas que no usan red ni llaves** (con un modelo falso o simulado), incluida una que compruebe la pausa de aprobación, y que pasan con `python -m pytest -q`.
- [ ] Una demo que se puede ejecutar como dice el README (sin llave o con un modelo gratuito, sin pagar nada).
- [ ] `specs/` con historia, SPEC y PLAN, un commit por tarea, `CASO.md`, datos inventados y los cuatro documentos (`README.md`, `ADR.md`, `USO_DE_IA.md`, `HARNESS.md`).

Con la opción C se evalúa con la misma rúbrica, pero las pruebas del equipo que trae la plantilla (16) las escribe usted, y en clase el apoyo se centra en la plantilla del curso.

**Hoy, en el canal:** su nombre (o la pareja), la opción (A, B o C) y el caso.

## Qué NO tiene que hacer

- Construir un agente desde cero (opciones A y B): el supervisor, los agentes, la aprobación y las pruebas del equipo ya vienen hechos.
- Usar datos reales, pagar o poner saldo en alguna cuenta: los datos del caso son inventados y la demo funciona sin llave.
- Presentar.

## Cómo entrega

```bash
git tag entrega-final
git push origin entrega-final
```

Y el enlace al repositorio de GitHub en el canal del curso. Si es privado, dé acceso a `darkanita`.

## Calendario

| Clase | Al terminar el día debería tener |
|---|---|
| **Lunes 14** (2 h, 75 min de taller) | Caso elegido, repositorio creado, historia y SPEC aprobada, primera herramienta empezada |
| **Miércoles 16** (90 min, 60 de taller) | Las dos herramientas con pruebas, la demo sin llave con su caso y las pruebas en verde |
| **Jueves 17** (2 h, todo taller) | Los cuatro documentos y la revisión final. **Entrega esa noche, 11:59 p. m.** |

## Cómo se evalúa

Se evalúa **lo que usted agrega**, no el agente de ejemplo.

| Qué | Puntos |
|---|---|
| Sus herramientas: hacen una cosa, están bien descritas, manejan errores, la de escritura pide permiso y tienen pruebas | 30 |
| Su especificación: historia, SPEC sin preguntas abiertas, PLAN y un commit por tarea | 20 |
| Su equipo: cada herramienta en el agente que corresponde, instrucciones de su caso y el ADR | 20 |
| Sus documentos y el uso responsable de la IA: README que alcanza para ejecutarlo, USO_DE_IA honesto, sin datos reales ni llaves | 20 |
| Pruebas en verde (`python -m pytest -q`) | 10 |
| **Total** | **100** |

Puntos extra (hasta 10): un servidor MCP, una herramienta que busque en documentos (RAG), una evaluación con el modelo real, una historia o un agente más, o un video corto de la demo.

## Antes de entregar

Corra el verificador (desde el repositorio del curso, después de `git pull`): `python proyecto-final/verificar_entrega.py ../mi-agente` (opción C: agregue `--plantilla-propia`).

- [ ] `python -m pytest -q` pasa en su computador.
- [ ] La demo usa **su** caso, no la biblioteca.
- [ ] Opción C: cumple la lista de lo mínimo.
- [ ] `git log --oneline` muestra un commit por tarea del plan.
- [ ] No hay llaves, `.env` ni datos reales en el repositorio.
- [ ] La etiqueta `entrega-final` está en GitHub y el enlace, en el canal.

Las instrucciones detalladas de la plantilla están en [`proyecto-final/README.md`](proyecto-final/README.md).
