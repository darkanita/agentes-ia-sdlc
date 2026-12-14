# Banco de casos del trabajo final

Elija **un** caso. **`mesa-ayuda` es el ejemplo resuelto que se muestra en clase: elija otro.** Cada uno trae `CASO.md` (quién lo usa, herramientas sugeridas, peticiones para probar y una historia para empezar) y sus **datos de prueba**. Todos los datos son inventados.

| Caso | Nombre | Qué hace el agente |
|---|---|---|
| `mesa-ayuda` | Mesa de ayuda de TI | Responde sobre el estado de los tickets y crea tickets nuevos (con aprobación). |
| `inventario` | Inventario de una tienda | Consulta existencias y registra pedidos a proveedores (con aprobación). |
| `taller-mecanico` | Agenda de un taller mecánico | Consulta la disponibilidad de los mecánicos y agenda citas (con aprobación). |
| `tareas-equipo` | Tareas de un equipo de desarrollo | Consulta las tareas del sprint y asigna tareas a las personas del equipo (con aprobación). |
| `gastos-viaje` | Gastos de viaje | Responde qué permite la política de gastos y registra gastos de viaje (con aprobación). |
| `revision-pr` | Revisión de pull requests | Resume el estado de los pull requests y registra comentarios de revisión (con aprobación). |
| `despliegues` | Estado de servicios y despliegues | Informa el estado de los servicios y solicita despliegues (con aprobación). |
| `indicadores-academicos` | Indicadores académicos | Responde indicadores (aprobación, deserción, promedio) y guarda reportes (con aprobación). |

Para crear su repositorio con el caso (desde la carpeta del curso):

```bash
python proyecto-final/crear_proyecto.py ../mi-agente --caso mesa-ayuda
```

Si ya creó su repositorio, el mismo comando solo agrega `CASO.md` y los datos del caso, sin tocar lo demás.

¿Tiene una idea propia? También vale: cree el repositorio sin `--caso`, copie [`PLANTILLA_CASO.md`](PLANTILLA_CASO.md) como `CASO.md` en su repositorio, llénelo y ponga sus datos **inventados** en `datos/`. Si prefiere usar su propia plantilla o proyecto, vea lo mínimo que debe cumplir en [`TRABAJO_FINAL.md`](../../TRABAJO_FINAL.md#tres-maneras-de-hacerlo).
