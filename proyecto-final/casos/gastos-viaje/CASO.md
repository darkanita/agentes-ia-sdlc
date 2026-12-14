# Caso · Gastos de viaje

**Quién lo usa:** Una persona de la oficina de viajes de una empresa ficticia.
**Qué hace el agente:** Responde qué permite la política de gastos y registra gastos de viaje (con aprobación).

## Los datos
Están en `datos/gastos.json`. Son **inventados**: puede cambiarlos o agregar registros.

`politica` (límites por día y categoría, desde qué valor se exige factura, categorías no reembolsables), `empleados`, `viajes` y `gastos` ya registrados. Valores en pesos, inventados.

**Casos borde que ya traen** (úselos en sus pruebas): G3 ya supera el límite de transporte (dato para detectar); E3 no tiene viaje; 50.000 exactos exigen factura (¿desde o más de?).

## Herramientas sugeridas
Necesita **dos** (tres en pareja), al menos **una de escritura**. Puede cambiarlas.

| Herramienta | Tipo | Qué hace | Errores que debe manejar (`ValueError`) |
|---|---|---|---|
| `consultar_politica(categoria)` | lectura | Límite diario de una categoría y si exige factura | Categoría que no existe o no reembolsable |
| `gastos_de(empleado)` | lectura | Gastos registrados de un empleado y cuánto suman | Empleado que no existe |
| `registrar_gasto(empleado, categoria, valor, tiene_factura)` | escritura | Registra un gasto si cumple la política | Empleado sin viaje; supera el límite; falta factura; categoría no reembolsable |

## Agentes sugeridos
- `consultas`: las herramientas de lectura.
- `acciones`: la de escritura (pide aprobación) y, si la necesita, alguna de lectura.

## Peticiones para probar su agente
1. ¿Cuánto puedo gastar al día en alimentación?
2. ¿Qué gastos tiene E1?
3. ¿Puedo reembolsar una multa?
4. Registra un almuerzo de 38.000 para E2, sin factura
5. Registra un taxi de 90.000 para E1 (debe fallar: supera el límite de transporte)

Úselas en el ejemplo de ejecución del README y como los cinco casos de su `HARNESS.md`.

## Una historia para empezar (`specs/0001-.../HISTORIA.md`)
**Como** persona de la oficina de viajes, **quiero** registrar un gasto de viaje validando la política, **para** no aprobar gastos que después hay que devolver.
