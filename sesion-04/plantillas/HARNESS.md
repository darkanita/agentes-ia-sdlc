# HARNESS.md · El harness de nuestro agente

<!--
PLANTILLA DEL HITO 2. Guárdela en su repositorio como HARNESS.md y llénela. Es parte del trabajo final (TRABAJO_FINAL.md).
El harness es todo lo que rodea al modelo para que el agente sea útil y seguro:
instrucciones, herramientas, permisos, aprobación humana, límites y manejo de errores.
Todavía no tiene que estar programado: es el DISEÑO que van a construir en las sesiones 5 y 6.
Borre estos comentarios al terminar.
-->

**Caso:** <!-- una línea: qué tarea resuelve y para quién (del README) -->
**Autor(a):** <!-- nombre -->

## 1. El grafo del agente

<!-- Dibújelo en Mermaid. Empiece con el de la sesión 4 y cámbielo para su caso. -->

```mermaid
graph TD
    START([inicio]) --> modelo
    modelo -. no pide herramientas .-> END([fin])
    modelo -. solo lectura .-> herramientas
    modelo -. escritura .-> aprobar
    aprobar -. sí .-> herramientas
    aprobar -. no .-> modelo
    herramientas --> modelo
```

## 2. Instrucciones

Están en [`instrucciones.md`](instrucciones.md). Las tres reglas más importantes:

1.
2.
3.

## 3. Herramientas

<!-- Una fila por herramienta. Pocas y bien descritas es mejor que muchas.
     Tipo: lectura (solo consulta) o escritura (cambia algo: guarda, envía, borra, crea). -->

| Herramienta | Qué hace (será su descripción) | Entradas | Salida | Tipo | ¿Qué pasa si falla? |
|---|---|---|---|---|---|
| `ejemplo_consultar` | | | | lectura | Mensaje de error claro que el modelo pueda leer |
| | | | | | |

## 4. Roles y permisos

<!-- Quién usa el agente y qué herramientas ve cada rol. Lo que no está marcado, no existe para ese rol. -->

| Herramienta | Rol 1: | Rol 2: |
|---|---|---|
| | ✅ | ✅ |
| | ❌ | ✅ |

¿Dónde se aplica el permiso? <!-- en el servidor MCP / al construir el agente / en ambos. Recuerde: una regla en las instrucciones NO es un permiso. -->

## 5. Aprobación humana

| Acción que requiere aprobación | Quién aprueba | Qué ve antes de aprobar | Si rechaza |
|---|---|---|---|
| | | | El agente explica qué no se hizo |

## 6. Límites

- Pasos máximos por pregunta:
- Tiempo o llamadas máximas al modelo:
- Qué hace el agente cuando llega al límite:
- Modelo y proveedor (gratuito): <!-- y qué pasa si responde 429 -->

## 7. Datos

- Datos que usa (siempre de prueba o sintéticos):
- Datos que el agente **nunca** debe mostrar ni enviar:

## 8. ¿Cómo sabremos que funciona?

<!-- Cinco preguntas o tareas con la respuesta esperada. En la sesión 7 se convierten en la evaluación automática. -->

| # | Pregunta o tarea | Respuesta o comportamiento esperado |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | Una que debe **rechazar** o **preguntar** | |
| 4 | Una con datos que no existen | |
| 5 | Una que requiere aprobación | |
