# Caso · <nombre de su caso>

<!-- Para un caso propio: copie este archivo a la raíz de su repositorio como CASO.md y llénelo. -->

**Quién lo usa:** <persona y lugar ficticio>.
**Qué hace el agente:** <qué consulta> y <qué cambia> (con aprobación).

## Los datos
Están en `datos/<archivo>.json` (o `.csv`). Son **inventados**: nada de datos reales de personas ni de una organización.

<Campos de cada registro.>

**Casos borde** (úselos en sus pruebas): <un registro que no existe, uno justo en el límite, uno vacío o inválido…>

## Herramientas
| Herramienta | Tipo | Qué hace |
|---|---|---|
| `<consultar_algo>` | lectura | … |
| `<cambiar_algo>` | escritura (pide permiso) | … |

## Agentes
- `consultas`: <solo lectura>
- `acciones`: <lectura + escritura con aprobación>

## Peticiones para probar su agente
1. <una consulta>
2. <una consulta con un dato que no existe>
3. <una acción que debe pedir permiso>

## Una historia para empezar
**Como** <rol>, **quiero** <acción>, **para** <beneficio>.
- CA1. …
- CA2. …
